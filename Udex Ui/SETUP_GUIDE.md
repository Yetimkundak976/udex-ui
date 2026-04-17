"# 🚀 UDEX UI - Complete Setup Guide



\## 📦 What You Got

"# 🚀 UDEX UI - Complete Setup Guide



\## 📦 What You Got



A complete futuristic desktop application with:

\- ✅ Typing animation with code scrolling

\- ✅ Beautiful ASCII art \\"UDEX UI\\" logo

\- ✅ Real-time CPU monitoring with graphs

\- ✅ Real-time RAM monitoring with graphs

\- ✅ System information display

\- ✅ Network statistics

\- ✅ Live terminal output

\- ✅ Particle effects

\- ✅ Sci-fi purple/cyan theme



---



\## 🎯 Quick Start (3 Methods)



\### Method 1: Run Directly (Python Required)



\*\*Step 1:\*\* Open Terminal/Command Prompt



\*\*Step 2:\*\* Navigate to the folder:

```bash

cd /path/to/udex\_ui

```



\*\*Step 3:\*\* Install dependencies (first time only):

```bash

pip install pygame psutil

```



\*\*Step 4:\*\* Run the app:

```bash

python udex\_ui.py

```



---



\### Method 2: Create .exe File (Windows) 🪟



\*\*Step 1:\*\* Double-click `build\_exe.bat` file

&nbsp;  - OR open Command Prompt and run:

&nbsp;  ```bash

&nbsp;  build\_exe.bat

&nbsp;  ```



\*\*Step 2:\*\* Wait for build to complete (30-60 seconds)



\*\*Step 3:\*\* Find your .exe file:

&nbsp;  - Location: `dist/UDEX\_UI.exe`

&nbsp;  - Double-click to run!



\*\*Step 4:\*\* (Optional) Move UDEX\_UI.exe to Desktop

&nbsp;  - You can now run it anytime by double-clicking!



---



\### Method 3: Manual .exe Build (Advanced)



\*\*Step 1:\*\* Open Command Prompt in the udex\_ui folder



\*\*Step 2:\*\* Install everything:

```bash

pip install pygame psutil pyinstaller

```



\*\*Step 3:\*\* Build the .exe:

```bash

pyinstaller --onefile --windowed --name \\"UDEX\_UI\\" udex\_ui.py

```



\*\*Step 4:\*\* Find output:

```

dist/UDEX\_UI.exe  ← This is your executable!

```



---



\## 🎮 How to Use



\### Keyboard Controls

\- \*\*ESC\*\* - Exit/Close the application

\- \*\*SPACE\*\* - Skip startup animations (go directly to dashboard)



\### What Happens When You Run It



1\. \*\*Stage 1: Boot Sequence (5 seconds)\*\*

&nbsp;  - Green text typing animation

&nbsp;  - System initialization messages

&nbsp;  - Keyboard typing sounds



2\. \*\*Stage 2: Logo Display (3 seconds)\*\*

&nbsp;  - Large \\"UDEX UI\\" ASCII art appears

&nbsp;  - Purple glow effect

&nbsp;  - Fade-in animation



3\. \*\*Stage 3: Dashboard (Continuous)\*\*

&nbsp;  - Live system monitoring

&nbsp;  - Real-time graphs update

&nbsp;  - All panels show current data



---



\## 📊 Dashboard Explained



\### Top Left: CPU USAGE Panel

\- Shows CPU usage percentage

\- Live graph of CPU over time

\- Updates every 0.5 seconds



\### Top Right: MEMORY USAGE Panel

\- Shows RAM usage percentage

\- Live graph of memory over time

\- Updates every 0.5 seconds



\### Middle Left: SYSTEM INFO Panel

\- Operating System name

\- Number of CPU cores

\- Total RAM installed

\- Disk usage percentage



\### Middle Right: NETWORK STATUS Panel

\- Connection status (ONLINE)

\- Total data sent (MB)

\- Total data received (MB)



\### Bottom: TERMINAL OUTPUT Panel

\- Live system messages

\- Timestamps for each message

\- Status updates



\### Top Right Corner: Live Clock

\- Shows current time (HH:MM:SS)

\- Updates every second



---



\## 🎨 Customization Guide



\### Change Colors



Open `udex\_ui.py` in a text editor and find these lines:



```python

\# Colors (Sci-Fi Theme - Purple/Cyan)

PURPLE = (138, 43, 226)  # Change RGB values

CYAN = (0, 255, 255)     # Change RGB values

GREEN = (0, 255, 0)      # Change RGB values

```



\*\*Example Color Schemes:\*\*



\*\*Blue/White Theme:\*\*

```python

PURPLE = (0, 100, 255)

CYAN = (255, 255, 255)

GREEN = (100, 200, 255)

```



\*\*Red/Orange Theme:\*\*

```python

PURPLE = (255, 50, 0)

CYAN = (255, 150, 0)

GREEN = (255, 100, 0)

```



\### Change Window Size



```python

WINDOW\_WIDTH = 1400  # Make wider or narrower

WINDOW\_HEIGHT = 900  # Make taller or shorter

```



\### Change Startup Messages



Find the `TypingAnimation` class and edit:



```python

self.lines = \[

&nbsp;   \\"YOUR CUSTOM MESSAGE 1\\",

&nbsp;   \\"YOUR CUSTOM MESSAGE 2\\",

&nbsp;   \\"YOUR CUSTOM MESSAGE 3\\",

]

```



\### Change Animation Speed



```python

self.typing\_speed = 2  # Higher = faster typing

```



---



\## 🛠️ Troubleshooting



\### Problem: \\"python is not recognized\\"

\*\*Solution:\*\* Install Python from python.org

\- Download Python 3.8 or higher

\- Check \\"Add Python to PATH\\" during installation



\### Problem: \\"pip is not recognized\\"

\*\*Solution:\*\* Reinstall Python with PATH option enabled



\### Problem: \\"pygame not found\\"

\*\*Solution:\*\* 

```bash

pip install pygame

```



\### Problem: \\"Module not found: psutil\\"

\*\*Solution:\*\*

```bash

pip install psutil

```



\### Problem: Black screen appears then closes

\*\*Solution:\*\* 

\- Update graphics drivers

\- Try running from terminal to see error messages:

```bash

python udex\_ui.py

```



\### Problem: .exe file won't run

\*\*Solution:\*\*

\- Run as Administrator (right-click → Run as administrator)

\- Check Windows Defender/Antivirus (may block new .exe files)

\- Add exception for UDEX\_UI.exe in your antivirus



\### Problem: \\"This app can't run on your PC\\"

\*\*Solution:\*\*

\- You may need to build on the target PC

\- Or build with: `pyinstaller --onefile udex\_ui.py` (without --windowed)



---



\## 📁 File Structure



```

udex\_ui/

│

├── udex\_ui.py              ← Main application (Python source)

├── requirements.txt        ← Dependencies list

├── README.md              ← Documentation

├── SETUP\_GUIDE.md         ← This file!

├── build\_exe.bat          ← Windows build script

├── build\_exe.sh           ← Linux/Mac build script

│

├── dist/                  ← Created after build

│   └── UDEX\_UI.exe       ← Your executable! 🎉

│

└── build/                 ← Build cache (can be deleted)

```



---



\## 🚀 Distribution Guide



\### Sharing Your .exe



After building, you only need to share:

\- `dist/UDEX\_UI.exe` file



\*\*The .exe is standalone!\*\* No Python required on the target computer.



\### Creating a Shortcut



\*\*Windows:\*\*

1\. Right-click `UDEX\_UI.exe`

2\. Click \\"Create shortcut\\"

3\. Move shortcut to Desktop

4\. (Optional) Rename to \\"UDEX UI\\"



---



\## 🎯 Advanced Features



\### Add Custom Icon



1\. Get an icon file (icon.ico)

2\. Put it in the udex\_ui folder

3\. Build with:

```bash

pyinstaller --onefile --windowed --icon=icon.ico --name \\"UDEX\_UI\\" udex\_ui.py

```



\### Create Installer



Use Inno Setup (Windows) or other installer creators to package your .exe into a professional installer.



---



\## 💡 Tips \& Tricks



1\. \*\*Better Performance\*\*: Close other apps when running for smoother graphs



2\. \*\*Fullscreen Mode\*\*: Edit window size to match your screen resolution



3\. \*\*Multiple Monitors\*\*: Drag the window to your preferred monitor



4\. \*\*Screenshots\*\*: Press Windows+Shift+S to capture cool screenshots



5\. \*\*Screen Recording\*\*: Use OBS Studio to record the animations



---



\## 📞 Need Help?



Check these in order:

1\. Read the error message carefully

2\. Check Troubleshooting section above

3\. Make sure Python 3.8+ is installed

4\. Verify all dependencies are installed: `pip list`

5\. Try running directly with Python first before building .exe



---



\## 🎉 You're All Set!



Your UDEX UI application is ready to use!



\*\*To run:\*\*

\- Windows: Double-click `dist/UDEX\_UI.exe`

\- Python: Run `python udex\_ui.py`

\- Linux: Run `./dist/UDEX\_UI`



\*\*Enjoy your futuristic system monitor!\*\* 🚀✨



---



\*\*Built with ❤️ using Python \& Pygame\*\*

"

A complete futuristic desktop application with:

\- ✅ Typing animation with code scrolling

\- ✅ Beautiful ASCII art \\"UDEX UI\\" logo

\- ✅ Real-time CPU monitoring with graphs

\- ✅ Real-time RAM monitoring with graphs

\- ✅ System information display

\- ✅ Network statistics

\- ✅ Live terminal output

\- ✅ Particle effects

\- ✅ Sci-fi purple/cyan theme



---



\## 🎯 Quick Start (3 Methods)



\### Method 1: Run Directly (Python Required)



\*\*Step 1:\*\* Open Terminal/Command Prompt



\*\*Step 2:\*\* Navigate to the folder:

```bash

cd /path/to/udex\_ui

```



\*\*Step 3:\*\* Install dependencies (first time only):

```bash

pip install pygame psutil

```



\*\*Step 4:\*\* Run the app:

```bash

python udex\_ui.py

```



---



\### Method 2: Create .exe File (Windows) 🪟



\*\*Step 1:\*\* Double-click `build\_exe.bat` file

&nbsp;  - OR open Command Prompt and run:

&nbsp;  ```bash

&nbsp;  build\_exe.bat

&nbsp;  ```



\*\*Step 2:\*\* Wait for build to complete (30-60 seconds)



\*\*Step 3:\*\* Find your .exe file:

&nbsp;  - Location: `dist/UDEX\_UI.exe`

&nbsp;  - Double-click to run!



\*\*Step 4:\*\* (Optional) Move UDEX\_UI.exe to Desktop

&nbsp;  - You can now run it anytime by double-clicking!



---



\### Method 3: Manual .exe Build (Advanced)



\*\*Step 1:\*\* Open Command Prompt in the udex\_ui folder



\*\*Step 2:\*\* Install everything:

```bash

pip install pygame psutil pyinstaller

```



\*\*Step 3:\*\* Build the .exe:

```bash

pyinstaller --onefile --windowed --name \\"UDEX\_UI\\" udex\_ui.py

```



\*\*Step 4:\*\* Find output:

```

dist/UDEX\_UI.exe  ← This is your executable!

```



---



\## 🎮 How to Use



\### Keyboard Controls

\- \*\*ESC\*\* - Exit/Close the application

\- \*\*SPACE\*\* - Skip startup animations (go directly to dashboard)



\### What Happens When You Run It



1\. \*\*Stage 1: Boot Sequence (5 seconds)\*\*

&nbsp;  - Green text typing animation

&nbsp;  - System initialization messages

&nbsp;  - Keyboard typing sounds



2\. \*\*Stage 2: Logo Display (3 seconds)\*\*

&nbsp;  - Large \\"UDEX UI\\" ASCII art appears

&nbsp;  - Purple glow effect

&nbsp;  - Fade-in animation



3\. \*\*Stage 3: Dashboard (Continuous)\*\*

&nbsp;  - Live system monitoring

&nbsp;  - Real-time graphs update

&nbsp;  - All panels show current data



---



\## 📊 Dashboard Explained



\### Top Left: CPU USAGE Panel

\- Shows CPU usage percentage

\- Live graph of CPU over time

\- Updates every 0.5 seconds



\### Top Right: MEMORY USAGE Panel

\- Shows RAM usage percentage

\- Live graph of memory over time

\- Updates every 0.5 seconds



\### Middle Left: SYSTEM INFO Panel

\- Operating System name

\- Number of CPU cores

\- Total RAM installed

\- Disk usage percentage



\### Middle Right: NETWORK STATUS Panel

\- Connection status (ONLINE)

\- Total data sent (MB)

\- Total data received (MB)



\### Bottom: TERMINAL OUTPUT Panel

\- Live system messages

\- Timestamps for each message

\- Status updates



\### Top Right Corner: Live Clock

\- Shows current time (HH:MM:SS)

\- Updates every second



---



\## 🎨 Customization Guide



\### Change Colors



Open `udex\_ui.py` in a text editor and find these lines:



```python

\# Colors (Sci-Fi Theme - Purple/Cyan)

PURPLE = (138, 43, 226)  # Change RGB values

CYAN = (0, 255, 255)     # Change RGB values

GREEN = (0, 255, 0)      # Change RGB values

```



\*\*Example Color Schemes:\*\*



\*\*Blue/White Theme:\*\*

```python

PURPLE = (0, 100, 255)

CYAN = (255, 255, 255)

GREEN = (100, 200, 255)

```



\*\*Red/Orange Theme:\*\*

```python

PURPLE = (255, 50, 0)

CYAN = (255, 150, 0)

GREEN = (255, 100, 0)

```



\### Change Window Size



```python

WINDOW\_WIDTH = 1400  # Make wider or narrower

WINDOW\_HEIGHT = 900  # Make taller or shorter

```



\### Change Startup Messages



Find the `TypingAnimation` class and edit:



```python

self.lines = \[

&nbsp;   \\"YOUR CUSTOM MESSAGE 1\\",

&nbsp;   \\"YOUR CUSTOM MESSAGE 2\\",

&nbsp;   \\"YOUR CUSTOM MESSAGE 3\\",

]

```



\### Change Animation Speed



```python

self.typing\_speed = 2  # Higher = faster typing

```



---



\## 🛠️ Troubleshooting



\### Problem: \\"python is not recognized\\"

\*\*Solution:\*\* Install Python from python.org

\- Download Python 3.8 or higher

\- Check \\"Add Python to PATH\\" during installation



\### Problem: \\"pip is not recognized\\"

\*\*Solution:\*\* Reinstall Python with PATH option enabled



\### Problem: \\"pygame not found\\"

\*\*Solution:\*\* 

```bash

pip install pygame

```



\### Problem: \\"Module not found: psutil\\"

\*\*Solution:\*\*

```bash

pip install psutil

```



\### Problem: Black screen appears then closes

\*\*Solution:\*\* 

\- Update graphics drivers

\- Try running from terminal to see error messages:

```bash

python udex\_ui.py

```



\### Problem: .exe file won't run

\*\*Solution:\*\*

\- Run as Administrator (right-click → Run as administrator)

\- Check Windows Defender/Antivirus (may block new .exe files)

\- Add exception for UDEX\_UI.exe in your antivirus



\### Problem: \\"This app can't run on your PC\\"

\*\*Solution:\*\*

\- You may need to build on the target PC

\- Or build with: `pyinstaller --onefile udex\_ui.py` (without --windowed)



---



\## 📁 File Structure



```

udex\_ui/

│

├── udex\_ui.py              ← Main application (Python source)

├── requirements.txt        ← Dependencies list

├── README.md              ← Documentation

├── SETUP\_GUIDE.md         ← This file!

├── build\_exe.bat          ← Windows build script

├── build\_exe.sh           ← Linux/Mac build script

│

├── dist/                  ← Created after build

│   └── UDEX\_UI.exe       ← Your executable! 🎉

│

└── build/                 ← Build cache (can be deleted)

```



---



\## 🚀 Distribution Guide



\### Sharing Your .exe



After building, you only need to share:

\- `dist/UDEX\_UI.exe` file



\*\*The .exe is standalone!\*\* No Python required on the target computer.



\### Creating a Shortcut



\*\*Windows:\*\*

1\. Right-click `UDEX\_UI.exe`

2\. Click \\"Create shortcut\\"

3\. Move shortcut to Desktop

4\. (Optional) Rename to \\"UDEX UI\\"



---



\## 🎯 Advanced Features



\### Add Custom Icon



1\. Get an icon file (icon.ico)

2\. Put it in the udex\_ui folder

3\. Build with:

```bash

pyinstaller --onefile --windowed --icon=icon.ico --name \\"UDEX\_UI\\" udex\_ui.py

```



\### Create Installer



Use Inno Setup (Windows) or other installer creators to package your .exe into a professional installer.



---



\## 💡 Tips \& Tricks



1\. \*\*Better Performance\*\*: Close other apps when running for smoother graphs



2\. \*\*Fullscreen Mode\*\*: Edit window size to match your screen resolution



3\. \*\*Multiple Monitors\*\*: Drag the window to your preferred monitor



4\. \*\*Screenshots\*\*: Press Windows+Shift+S to capture cool screenshots



5\. \*\*Screen Recording\*\*: Use OBS Studio to record the animations



---



\## 📞 Need Help?



Check these in order:

1\. Read the error message carefully

2\. Check Troubleshooting section above

3\. Make sure Python 3.8+ is installed

4\. Verify all dependencies are installed: `pip list`

5\. Try running directly with Python first before building .exe



---



\## 🎉 You're All Set!



Your UDEX UI application is ready to use!



\*\*To run:\*\*

\- Windows: Double-click `dist/UDEX\_UI.exe`

\- Python: Run `python udex\_ui.py`

\- Linux: Run `./dist/UDEX\_UI`



\*\*Enjoy your futuristic system monitor!\*\* 🚀✨



---



\*\*Built with ❤️ using Python \& Pygame\*\*

"

