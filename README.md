<div align="center">
 <img src="assets/logo.png">
 <p><b>ClockTemp</b> is a TUI clock inspired by <a href="https://github.com/xorg62/tty-clock">tty-clock</a> that displays the time, date, temperature and more.</p><br>
 <a href="https://github.com/arthur-dnts/ClockTemp/stargazers"><img src="https://img.shields.io/github/stars/arthur-dnts/ClockTemp?&style=for-the-badge&color=F2F4F8&labelColor=161616"></a>
 <a href="https://github.com/arthur-dnts/ClockTemp/blob/main/LICENSE"><img src="https://img.shields.io/github/license/arthur-dnts/ClockTemp?&style=for-the-badge&color=F2F4F8&labelColor=161616"></a>
 <a href="https://github.com/arthur-dnts/ClockTemp/releases"><img src="https://img.shields.io/github/v/release/arthur-dnts/ClockTemp?style=for-the-badge&color=F2F4F8&labelColor=161616&label=Version"></a>
 <img src="https://img.shields.io/github/last-commit/arthur-dnts/ClockTemp?&style=for-the-badge&color=F2F4F8&labelColor=161616">
 <img src="https://img.shields.io/badge/-Linux-161616?style=for-the-badge&logo=linux&color=F2F4F8&labelColor=161616&logoColor=F2F4F8">
 <img src="assets/Screenshot.png">
 <a href="#installation">Installation</a> • <a href="#remove-clocktemp">Uninstall</a> • <a href="#commands-and-interactive-keys-list">Commands and Keys</a> • <a href="#credits">Credits</a> • <a href="#resources-used">Resources Used</a> • <a href="#contributors"> Contributors </a>  
</div>

## Installation

> [!IMPORTANT]
Prerequisites: [Python](https://www.python.org/) version 3.x and [requests](https://pypi.org/project/requests/) library

1. Clone the repository to have local access to all the necessary files. You can do this using the following command:
 ```
 git clone https://github.com/arthur-dnts/ClockTemp.git
 ```

2. On your terminal navigate to the project directory
  ```
  cd YOUR/DIRECTORY/ClockTemp/script
  ```
3. Run the <code>install.sh</code> file to install ClockTemp into your environment variables
 ```
 sudo ./install.sh
 ```
4. Now whenever you run the <code>clocktemp</code> command in your terminal the script will work
 ```
 clocktemp
 ```

> [!TIP]
Since ClockTemp has many customization options, you can create an alias in Bashrc / Zshrc  to set the desired options once.

1. On your terminal:
> 1.1. If you use Bash or ZSH:
  ```
  nano ~/.bashrc OR ~/.zshrc
  ```
> 1.2. If you use Fish:
  ```
  nano ~/.config/fish/config.fish
  ```
2. At the end of the file add your custom configuration
>2.1. If you use Bash or ZSH:
 ```
 alias clocktemp='clocktemp -d dmy -S -P -lat LATITUDE -lon LONGITUDE -c FOREGROUND_COLOR -b BACKGROUND_COLOR'
 ```
>2.2. If you use Fish:
```
alias clocktemp "clocktemp -d dmy -S -P -lat LATITUDE -lon LONGITUDE -c FOREGROUND_COLOR -b BACKGROUND_COLOR"
```
3. Save your changes pressing <code>CTRL + O</code> > <code>ENTER</code> and exit with <code>CTRL + X</code>

4. Apply changes on your terminal
 ```
 source ~/.bashrc OR source ~/.zshrc OR source ~/.config/fish/config.fish 
 ```

5. Now whenever you run the <code>clocktemp</code> command without arguments the alias will cause the previously saved settings to be loaded.

## Remove ClockTemp

> [!NOTE]
If you want to remove ClockTemp from your environment variables, follow these steps:

1. Run this command to remove the clocktemp folder from local/bin
 ```
 sudo rm /usr/local/bin/clocktemp
 ```
2. Run this another command to remove the clocktemp folder from local/share
 ```
 sudo rm -r /usr/local/share/clocktemp
 ```

## Commands and Interactive Keys list

| COMMAND | CHOICES | DEFAULT | FUNCTION |
|:-------:|:-------:|:-------:|:--------:|
| -h, --help | --- | --- | Show help message and exit |
| -v, --version | --- | --- | Show programs version and exit |
| -s, --stopwatch | --- | --- | Start directly in stopwatch mode |
| -t, --timer | Optional minutes (e.g. 5) | --- | Start directly in timer mode |
| -d, --date     | mdy / dmy |   mdy   | Change date format between MM/DD/YYYY and DD/MM/YYYY |
| -T, --time     | --- |   12    | Enable 24-hour in clock mode |
| -F, --fahrenheit     | --- |   ºC    | Change temperature unit to Fahrenheit |
| -B, --bold     | --- |   Disabled    | Enable bold characters |
| -S, --seconds | --- |   Disabled    | Enable seconds in clock mode |
| -P, --pause      | --- |   Disabled    | Pause timer/stopwatch after reset |
| -c      | white / black / red / yellow / green / cyan / blue / magenta |   white    | Change foreground color |
| -b      | default / white / black / red / yellow / green / cyan / blue / magenta |   default    | Change background color |
| -lat    | Latitude [-90º, 90º] |   ---    | Use the users latitude to get weather data from Open-Meteo API |
| -lon    | Longitude [-180º, 180º] |   ---    | Use the users longitude to get weather data from Open-Meteo API |

Example command:
 ```
 clocktemp -T -d dmy -S -lat 6.97 -lon 158.22 -c cyan -b white
 ```

|   KEYS   | FUNCTION |
|:--------:|:--------:|
| w        | Switch to clock mode |
| c        | Switch to calendar mode |
| s        | Switch to stopwatch mode |
| t        | Switch to timer mode |
| r        | Reset (only in stopwatch or timer modes) |
| ?        | Switch to help menu |
| SPACEBAR | Pause/Resume (only in stopwatch or timer modes) |
| < / ,    | Previous month (only in calendar mode) |
| > / .    | Next month (only in calendar mode) |
| q or ESC | Quit program |
  
## Credits

The digit display matrix of <code>clock.py</code> archive was adapted from [tty-clock](https://github.com/xorg62/tty-clock), licensed under the BSD-3 Clause:

```
Copyright (c) 2009-2018 tty-clock contributors
Copyright (c) 2008-2009 Martin Duquesnoy <xorg62@gmail.com>
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright
  notice, this list of conditions and the following disclaimer.
* Redistributions in binary form must reproduce the above
  copyright notice, this list of conditions and the following disclaimer in the
  documentation and/or other materials provided with the distribution.
* Neither the name of the tty-clock nor the names of its
  contributors may be used to endorse or promote products derived from this
  software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND
ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED
WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE LIABLE FOR
ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES
(INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES;
LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON
ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
(INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS
SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
```

## Resources used

This project was made using <code>Python</code> version 3.10.12, the <code>Requests</code> library and <code>Open-Meteo</code> API to collect weather data.

## License

The <code>ClockTemp</code> project as a whole is licensed under the GNU General Public License v3 (GPLv3). See the <a href="https://github.com/arthur-dnts/ClockTemp/blob/main/LICENSE">LICENSE</a> file for details.

## Contributors

| [<div><img width=100 src="https://avatars.githubusercontent.com/u/73240555?v=4"><br><span>Arthur D.</span></div>][Arthur D.] | [<div><img width=100 src="https://avatars.githubusercontent.com/u/193435795?v=4"><br><span>binsld</span></div>][Sergeev Lev] | [<div><img width=100 src="https://avatars.githubusercontent.com/u/132654506?v=4"><br><span>Keithse</span></div>][Keithsel] | [<div><img width=100 src="https://avatars.githubusercontent.com/u/86223428?v=4"><br><span>Keithse</span></div>][KarthickRaghul] |
|:-------:|:-------:|:-------:|:-------:|

## Star History

<a href="https://www.star-history.com/#arthur-dnts/ClockTemp&Timeline">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=arthur-dnts/ClockTemp&type=Timeline&theme=dark" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=arthur-dnts/ClockTemp&type=Timeline" />
   <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=arthur-dnts/ClockTemp&type=Timeline" />
 </picture>
</a>

<!--Contributors-->
[Arthur D.]: https://github.com/arthur-dnts
[Sergeev Lev]: https://github.com/binsld
[Keithsel]: https://github.com/Keithsel
[KarthickRaghul]: https://github.com/KarthickRaghul
