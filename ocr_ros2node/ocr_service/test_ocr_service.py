'''
Copyright (c) Qualcomm Technologies, Inc. All rights reserved.
SPDX-License-Identifier: BSD-3-Clause-Clear
'''
import pathlib

import pytest

PACKAGE_DIR = pathlib.Path(__file__).parent


def test_modules_compile():
    modules = [
        'ocr_client.py',
        'ocr_server.py',
        'ocr_service.py',
        'ocr_testnode.py',
    ]
    for module in modules:
        source = (PACKAGE_DIR / module).read_text()
        compile(source, module, 'exec')


def test_output_topic_name():
    ocr_server = pytest.importorskip('ocr_service.ocr_server')
    make_output_topic = ocr_server.OcrService.make_output_topic

    assert make_output_topic(None, '/camera/front/image_raw') == '/camera/front/image_raw_ocr'
    assert make_output_topic(None, '/camera/front/image_raw/') == '/camera/front/image_raw_ocr'
