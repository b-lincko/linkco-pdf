//! Filter parameters are read only for filters that can use them.

use pdfcraft_cos::{Dict, Object, Stream};

fn params(predictor: i64) -> Object {
    let mut dict = Dict::new();
    dict.set(b"Predictor".to_vec(), Object::Int(predictor));
    Object::Dict(dict)
}

#[test]
fn extra_parameters_do_not_change_filter_alignment() {
    let mut dict = Dict::new();
    dict.set(b"Filter".to_vec(), Object::Array(vec![Object::name("FlateDecode"), Object::name("Crypt"), Object::name("LZWDecode")]));
    let mut entries = vec![params(2), params(9), params(12)];
    entries.extend(vec![Object::Null; 10_000]);
    dict.set(b"DecodeParms".to_vec(), Object::Array(entries));
    let stream = Stream::from_raw(dict, Vec::new());
    let filters = stream.filters();
    assert_eq!(filters.len(), 2);
    assert_eq!(filters[0].1.predictor, 2);
    // Crypt is skipped, but still occupies its original parameter position.
    assert_eq!(filters[1].1.predictor, 12);
}

#[test]
fn single_dictionary_and_missing_parameters_keep_their_existing_meaning() {
    let mut dict = Dict::new();
    dict.set(b"Filter".to_vec(), Object::Array(vec![Object::name("FlateDecode"), Object::name("LZWDecode")]));
    dict.set(b"DecodeParms".to_vec(), params(2));
    let stream = Stream::from_raw(dict, Vec::new());
    let filters = stream.filters();
    assert_eq!(filters[0].1.predictor, 2);
    assert_eq!(filters[1].1.predictor, 1);

    let mut no_filter = Dict::new();
    no_filter.set(b"DecodeParms".to_vec(), Object::Array(vec![Object::Null; 10_000]));
    assert!(Stream::from_raw(no_filter, Vec::new()).filters().is_empty());
}
