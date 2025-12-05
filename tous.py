#!/usr/bin/python3
import os
import json
import re

def get_name():
    return os.path.basename(os.getcwd())

def url_to_ns(url):
    rd = re.match(r'^([^:]+://[^/]+/)', url)
    if rd:
        return rd[1]
    return url

with open('manifest.json') as f:
    manifest = json.load(f)

content = ''
for script_info in manifest['content_scripts']:
    for js_file in script_info['js']:
        with open(js_file) as f:
            content += "\n"
            content += f.read()

with open(f'{get_name()}.user.js', 'w', encoding='utf-8') as f:
    f.write( "// ==UserScript==\n")
    f.write(f"// @name        {manifest['name']}\n")
    f.write(f"// @description {manifest['description']}\n")
    f.write(f"// @version     {manifest['version']}\n")
    if manifest['homepage_url']:
        f.write(f"// @namespace   {url_to_ns(manifest['homepage_url'])}\n")
        f.write(f"// @homepage    {manifest['homepage_url']}\n")
    f.write(f"// @author      {manifest['author']}\n")
    for script_info in manifest['content_scripts']:
        for match in script_info['matches']:
            f.write(f"// @match       {match}\n")
        for exclude in script_info.get('exclude_matches', []):
            f.write(f"// @exclude     {exclude}\n")
    f.write( "// @grant       none\n")
    f.write( "// @noframes\n")
    f.write( "// ==/UserScript==\n")
    f.write(content)
