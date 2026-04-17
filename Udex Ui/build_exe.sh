"#!/bin/bash

echo \"================================\"
echo \"  UDEX UI - Building Executable\"
echo \"================================\"
echo \"\"

echo \"Installing dependencies...\"
pip3 install -r requirements.txt

echo \"\"
echo \"Creating executable...\"
pyinstaller --onefile --windowed --name \"UDEX_UI\" udex_ui.py

echo \"\"
echo \"================================\"
echo \"  Build Complete!\"
echo \"================================\"
echo \"\"
echo \"Your executable is located at:\"
echo \"dist/UDEX_UI\"
echo \"\"
echo \"You can now run it!\"
echo \"\"
"