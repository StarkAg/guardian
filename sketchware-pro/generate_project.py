#!/usr/bin/env python3
"""Generate the privacy-first Sketchware Pro starter backup."""

import json
import os
import subprocess
import tempfile
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "Guardian_Sketchware_Pro.swb"
KEY = b"sketchwaresecure"
KEY_HEX = KEY.hex()
PROJECT_ID = "1001"
PACKAGE = "com.childprotect.guardian.sketchware"


def encrypt(value: str) -> bytes:
    result = subprocess.run(
        [
            "openssl",
            "enc",
            "-aes-128-cbc",
            "-K",
            KEY_HEX,
            "-iv",
            KEY_HEX,
        ],
        input=value.encode("utf-8"),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    )
    return result.stdout


def view_component(
    component_id: str,
    component_type: str,
    type_id: int,
    parent: str,
    index: int,
    text: str = "",
    hint: str = "",
    text_size: int = 14,
    height: int = -2,
    input_type: int = 1,
) -> dict:
    return {
        "adSize": "",
        "adUnitId": "",
        "alpha": 1.0,
        "checked": 0,
        "choiceMode": 0,
        "clickable": 1,
        "convert": component_type,
        "customView": "",
        "dividerHeight": 1,
        "enabled": 1,
        "firstDayOfWeek": 1,
        "id": component_id,
        "image": {"rotate": 0, "scaleType": "CENTER"},
        "indeterminate": "false",
        "index": index,
        "inject": "",
        "layout": {
            "backgroundColor": 16777215,
            "borderColor": -16740915,
            "gravity": 16,
            "height": height,
            "layoutGravity": 0,
            "marginBottom": 6,
            "marginLeft": 4,
            "marginRight": 4,
            "marginTop": 6,
            "orientation": -1,
            "paddingBottom": 8,
            "paddingLeft": 8,
            "paddingRight": 8,
            "paddingTop": 8,
            "weight": 0,
            "weightSum": 0,
            "width": -1,
        },
        "max": 100,
        "parent": parent,
        "parentAttributes": {},
        "parentType": 0,
        "preId": component_id,
        "preIndex": index,
        "preParentType": 0,
        "progress": 0,
        "progressStyle": "?android:progressBarStyle",
        "scaleX": 1.0,
        "scaleY": 1.0,
        "spinnerMode": 1,
        "text": {
            "hint": hint,
            "hintColor": -10453621,
            "imeOption": 0,
            "inputType": input_type,
            "line": 0,
            "singleLine": 0,
            "text": text,
            "textColor": -16777216,
            "textFont": "default_font",
            "textSize": text_size,
            "textType": 0,
        },
        "translationX": 0.0,
        "translationY": 0.0,
        "type": type_id,
    }


def root_component() -> dict:
    root = view_component("linear1", "LinearLayout", 0, "root", 0, height=-1)
    root["layout"].update(
        {
            "gravity": 3,
            "marginBottom": 0,
            "marginLeft": 0,
            "marginRight": 0,
            "marginTop": 0,
            "orientation": 1,
            "paddingBottom": 20,
            "paddingLeft": 20,
            "paddingRight": 20,
            "paddingTop": 20,
        }
    )
    root["preIndex"] = -1
    root["preParentType"] = -1
    return root


def code_block(code: str) -> str:
    return json.dumps(
        {
            "color": -10701022,
            "id": "10",
            "nextBlock": -1,
            "opCode": "addSourceDirectly",
            "parameters": [code],
            "spec": "add source directly %s.inputOnly",
            "subStack1": -1,
            "subStack2": -1,
            "type": " ",
            "typeName": "",
        },
        separators=(",", ":"),
    )


def build_files() -> dict[str, bytes]:
    project = {
        "custom_icon": False,
        "sc_ver_code": "1",
        "my_ws_name": "Guardian Sketchware",
        "color_accent": -14575886,
        "my_app_name": "Guardian Setup",
        "sc_ver_name": "1.0",
        "sc_id": PROJECT_ID,
        "color_primary": -14575886,
        "color_control_highlight": -14575886,
        "color_control_normal": -14575886,
        "my_sc_reg_dt": "20261211120000",
        "sketchware_ver": 150,
        "isIconAdaptive": False,
        "my_sc_pkg_name": PACKAGE,
        "color_primary_dark": -14575886,
    }
    activity_file = (
        "@activity\n"
        '{"fileName":"main","fileType":0,"keyboardSetting":0,"options":0,'
        '"orientation":0,"theme":-1}\n'
        "@customview\n"
    )

    components = [
        root_component(),
        view_component("textview1", "TextView", 4, "linear1", 0,
                       "Guardian setup", text_size=24),
        view_component("textview2", "TextView", 4, "linear1", 1,
                       "A local-only Sketchware Pro starter. It does not read SMS, "
                       "collect location, or track a device remotely.", text_size=14),
        view_component("textview3", "TextView", 4, "linear1", 2,
                       "Device owner name", text_size=14),
        view_component("edittext1", "EditText", 5, "linear1", 3,
                       hint="Enter a name", input_type=1),
        view_component("textview4", "TextView", 4, "linear1", 4,
                       "Emergency contact (stored only on this device)", text_size=14),
        view_component("edittext2", "EditText", 5, "linear1", 5,
                       hint="Optional phone number", input_type=3),
        view_component("button1", "Button", 3, "linear1", 6,
                       "Save local setup", text_size=14),
        view_component("textview5", "TextView", 4, "linear1", 7,
                       "No SMS or location monitoring is active.", text_size=12),
    ]
    view_data = "@main.xml\n" + "\n".join(
        json.dumps(component, separators=(",", ":")) for component in components
    ) + "\n"

    logic_data = "\n".join(
        [
            "@MainActivity.java_var",
            "",
            "@MainActivity.java_list",
            "",
            "@MainActivity.java_func",
            "",
            "@MainActivity.java_components",
            "",
            "@MainActivity.java_events",
            '{"eventName":"onClick","eventType":1,"targetId":"button1","targetType":3}',
            "",
            "@MainActivity.java_onCreate_initializeLogic",
            code_block(
                'android.content.SharedPreferences guardianPrefs = '
                'getSharedPreferences("guardian_local_setup", MODE_PRIVATE);'
                'edittext1.setText(guardianPrefs.getString("owner_name", ""));'
                'edittext2.setText(guardianPrefs.getString("emergency_contact", ""));'
            ),
            "",
            "@MainActivity.java_button1_onClick",
            code_block(
                'getSharedPreferences("guardian_local_setup", MODE_PRIVATE).edit()'
                '.putString("owner_name", edittext1.getText().toString())'
                '.putString("emergency_contact", edittext2.getText().toString())'
                '.apply();'
                'textview5.setText("Saved locally on this device.");'
                'android.widget.Toast.makeText(getApplicationContext(), '
                '"Saved locally", android.widget.Toast.LENGTH_SHORT).show();'
            ),
            "",
        ]
    )

    view_root = json.dumps(
        {
            "main.xml": {
                "attributes": {
                    "android:layout_width": "match_parent",
                    "android:layout_height": "match_parent",
                    "android:orientation": "vertical",
                },
                "class_name": "LinearLayout",
            }
        },
        separators=(",", ":"),
    )
    resource_data = "@images\n@sounds\n@fonts\n"
    library_data = (
        "@firebaseDB\n"
        "@compat\n"
        "@admob\n"
        "@googleMap\n"
    )
    empty_resources = b""

    files = {
        "project": encrypt(json.dumps(project, separators=(",", ":"))),
        "data/file": encrypt(activity_file),
        "data/view": encrypt(view_data),
        "data/view_root": view_root.encode("utf-8"),
        "data/logic": encrypt(logic_data),
        "data/resource": encrypt(resource_data),
        "data/library": encrypt(library_data),
        "data/custom_blocks": encrypt(""),
        "data/project_config": b'{"enable_viewbinding":"true","xml_command":"true"}',
        "data/compile_log": b"",
        "data/permission": b"",
        "data/proguard": b"",
        "data/proguard-rules.pro": b"",
        "data/stringfog": b"",
        "resources/fonts/.nomedia": empty_resources,
        "resources/icons/.nomedia": empty_resources,
        "resources/images/.nomedia": empty_resources,
        "resources/sounds/.nomedia": empty_resources,
    }
    return files


def main() -> None:
    files = build_files()
    ROOT.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=ROOT, suffix=".swb.tmp", delete=False) as temp:
        temp_path = Path(temp.name)
    try:
        with zipfile.ZipFile(temp_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            for name, contents in files.items():
                archive.writestr(name, contents)
        os.replace(temp_path, OUTPUT)
    finally:
        if temp_path.exists():
            temp_path.unlink()
    print(OUTPUT)


if __name__ == "__main__":
    main()
