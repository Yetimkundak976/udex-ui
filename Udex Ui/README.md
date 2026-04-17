"# UDEX UI - Futuristic System Monitor 🚀



A sci-fi inspired desktop application with real-time system monitoring, inspired by eDEX-UI.



\## Features



✨ \*\*Startup Animations\*\*

\- Typing animation with code scrolling

\- Animated ASCII art logo

\- Particle effects



📊 \*\*Real-time System Monitoring\*\*

\- CPU usage with live graph

\- Memory (RAM) usage tracking

\- Network statistics

\- System information display

\- Live terminal output



🎨 \*\*Futuristic UI\*\*

\- Purple/Cyan color scheme

\- Glowing effects

\- Sci-fi themed panels

\- Smooth animations



\## Installation \& Running



\### Method 1: Run with Python



1\. Install dependencies:

```bash

pip install -r requirements.txt

```



2\. Run the application:

```bash

python udex\_ui.py

```



\### Method 2: Create .exe File (Windows)



1\. Install dependencies:

```bash

pip install -r requirements.txt

```



2\. Create the .exe file:

```bash

pyinstaller --onefile --windowed --name \\"UDEX\_UI\\" udex\_ui.py

```



3\. Find your .exe file in the `dist/` folder:

```

dist/UDEX\_UI.exe

```



\### Method 3: Create .exe with Icon (Optional)



If you have an icon file (icon.ico):

```bash

pyinstaller --onefile --windowed --icon=icon.ico --name \\"UDEX\_UI\\" udex\_ui.py

```



\## Controls



\- \*\*ESC\*\* - Exit application

\- \*\*SPACE\*\* - Skip to dashboard (during startup)



\## System Requirements



\- Python 3.8 or higher

\- Windows/Linux/macOS

\- 100MB free disk space

\- 512MB RAM minimum



\## Screenshots



\### Startup Sequence

1\. Code typing animation with green terminal text

2\. UDEX UI animated logo with purple glow

3\. Real-time dashboard with system monitors



\### Dashboard Panels

\- \*\*CPU Usage\*\* - Live percentage and graph

\- \*\*Memory Usage\*\* - RAM tracking with graph

\- \*\*System Info\*\* - OS, CPU cores, total RAM, disk usage

\- \*\*Network Status\*\* - Sent/received data

\- \*\*Terminal\*\* - Live system messages

\- \*\*Clock\*\* - Real-time clock display



\## Customization



\### Change Colors

Edit the color constants in `udex\_ui.py`:

```python

PURPLE = (138, 43, 226)

CYAN = (0, 255, 255)

GREEN = (0, 255, 0)

```



\### Adjust Window Size

```python

WINDOW\_WIDTH = 1400

WINDOW\_HEIGHT = 900

```



\### Change Startup Messages

Edit the `TypingAnimation` class:

```python

self.lines = \[

&nbsp;   \\"YOUR CUSTOM MESSAGE HERE\\",

&nbsp;   \\"ANOTHER LINE\\",

]

```



\## Building for Distribution



\### Windows .exe

```bash

pyinstaller --onefile --windowed --name \\"UDEX\_UI\\" udex\_ui.py

```



\### Linux Binary

```bash

pyinstaller --onefile --name \\"UDEX\_UI\\" udex\_ui.py

```



\### macOS App

```bash

pyinstaller --onefile --windowed --name \\"UDEX\_UI\\" udex\_ui.py

```



\## Troubleshooting



\*\*Issue: \\"pygame not found\\"\*\*

```bash

pip install pygame

```



\*\*Issue: \\"psutil not found\\"\*\*

```bash

pip install psutil

```



\*\*Issue: Black screen\*\*

\- Make sure your graphics drivers are up to date

\- Try running without `--windowed` flag



\*\*Issue: .exe won't run\*\*

\- Check if antivirus is blocking it

\- Run as administrator



\## File Structure



```

udex\_ui/

├── udex\_ui.py           # Main application

├── requirements.txt     # Python dependencies

├── README.md           # This file

├── dist/               # Generated .exe files (after build)

└── build/              # Build files (after build)

```



\## License



Free to use and modify!



\## Credits



Inspired by eDEX-UI and sci-fi terminal aesthetics.

Built with Python, Pygame, and love. 💜



---



\*\*Enjoy your futuristic desktop experience!\*\* 🚀✨

"

