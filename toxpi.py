#!/usr/bin/python3
import os
import json
import re
from zipfile import ZipFile

def get_name():
    return os.path.basename(os.getcwd())

def url_to_dm(url):
    rd = re.match(r'^[^:]+://([^/]+)', url)
    if rd:
        return rd[1]
    return None

with open('manifest.json') as f:
    manifest = json.load(f)

paths = []
for script_info in manifest['content_scripts']:
    paths.extend(script_info['js'])
paths.extend(manifest.get('icons', {}).values())

name = get_name()
if manifest['homepage_url']:
    at_domain = '@'+url_to_dm(manifest['homepage_url'])
else:
    at_domain = ''
with ZipFile(f'{name}.unsigned.xpi', mode='w') as zip:
    manifest['browser_specific_settings'] = {
        "gecko": {
            "data_collection_permissions": {"required": ["none"]},
            "id": f"{name}{at_domain}"
        },
    }
    zip.writestr('manifest.json', json.dumps(manifest))
    for path in paths:
        zip.write(path)
