#!/usr/bin/env python3
"""Verify an explicit counterexample using exact rational interval arithmetic."""
import json
import re
import sys
from fractions import Fraction
from pathlib import Path

if __package__ in (None, ''):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verifier.model import Inconclusive, response


def unique_object(pairs):
    result = {}
    for key,value in pairs:
        if key in result:
            raise ValueError('duplicate JSON key')
        result[key] = value
    return result


def rational(value):
    if not isinstance(value, str) or not re.fullmatch(r'-?\d+(?:/\d+|\.\d+)?', value):
        raise ValueError('rational values must be decimal or fraction strings')
    if len(value) > 1250:
        raise ValueError('rational token too long')
    q = Fraction(value)
    if max(q.numerator.bit_length(),q.denominator.bit_length()) > 4096:
        raise ValueError('rational exceeds 4096 bits')
    return q


def validate(obj):
    required = {'schema','contacts_turns','hole_radii'}
    optional = {'precision_bits','max_terms'}
    if not isinstance(obj, dict) or not required <= obj.keys() or obj.keys()-required-optional:
        raise ValueError('expected schema, contacts_turns, hole_radii and optional budgets')
    if type(obj['schema']) is not int or obj['schema'] != 1:
        raise ValueError('schema must be integer 1')
    if not isinstance(obj['contacts_turns'],list) or len(obj['contacts_turns']) != 3:
        raise ValueError('contacts_turns must contain three rational strings')
    if not isinstance(obj['hole_radii'],list) or len(obj['hole_radii']) != 2:
        raise ValueError('hole_radii must contain two rational strings')
    contacts = tuple(map(rational,obj['contacts_turns']))
    radii = tuple(map(rational,obj['hole_radii']))
    if not 0 < contacts[0] < contacts[1] < contacts[2] < 1:
        raise ValueError('require 0 < u1 < u2 < u3 < 1')
    if not 0 < radii[0] < radii[1] < 1:
        raise ValueError('require 0 < a1 < a2 < 1')
    bits,terms = obj.get('precision_bits',256),obj.get('max_terms',4096)
    if type(bits) is not int or not 96 <= bits <= 2048:
        raise ValueError('precision_bits must be an integer from 96 to 2048')
    if type(terms) is not int or not 1 <= terms <= 20000:
        raise ValueError('max_terms must be an integer from 1 to 20000')
    return contacts,radii,bits,terms


def verdict(obj):
    contacts,radii,bits,terms = validate(obj)
    try:
        first,m1 = response(radii[0],contacts,bits,terms)
        second,m2 = response(radii[1],contacts,bits,terms)
    except Inconclusive as exc:
        return {'valid':False,'input_valid':True,'status':'inconclusive','reason':str(exc)}
    difference = second-first
    if difference.lo > 0:
        status,valid = 'counterexample_verified',True
    elif difference.hi <= 0:
        status,valid = 'not_a_counterexample',False
    else:
        status,valid = 'inconclusive',False
    return {'valid':valid,'input_valid':True,'status':status,
            'counterexample_verified':valid,
            'F_a1':first.payload(),'F_a2':second.payload(),
            'difference_F_a2_minus_F_a1':difference.payload(),
            'evaluations':[m1,m2]}


def main():
    if len(sys.argv) != 2:
        print(json.dumps({'valid':False,'status':'invalid_input',
                          'reason':'usage: python verifier/check.py SUBMISSION_DIR'}))
        return 2
    try:
        path = Path(sys.argv[1])/'counterexample.json'
        if not path.is_file() or path.is_symlink() or path.stat().st_size > 16384:
            raise ValueError('counterexample.json must be a regular file of at most 16384 bytes')
        obj = json.loads(path.read_text(encoding='utf-8'),object_pairs_hook=unique_object,
                         parse_constant=lambda x: (_ for _ in ()).throw(ValueError('non-finite JSON')))
        result = verdict(obj)
    except (ValueError,ZeroDivisionError,OSError,UnicodeError,ArithmeticError) as exc:
        result = {'valid':False,'input_valid':False,'status':'invalid_input','reason':str(exc)}
    print(json.dumps(result,sort_keys=True,separators=(',',':')))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
