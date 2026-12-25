#!/usr/bin/python3

"""
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
# See <https://www.gnu.org/licenses/> for details.
"""

from modes import draw_clock, draw_calendar, draw_stopwatch, draw_timer, help_menu, check_window
from datetime import datetime
from tools import Colors, Keys
import argparse
import curses
import select
import math
import time
import sys

# Add the path to the clocktemp module
sys.path.append("/usr/local/share/clocktemp")
VERSION = "1.3.0"

def parse_args():
    # Args to command line
    parser = argparse.ArgumentParser(prog="ClockTemp", description="ClockTemp is a simple and customizable TUI clock that displays time, date, temperature and more!", epilog="View more on GitHub: https://github.com/arthur-dnts/ClockTemp", add_help=False)
    parser.add_argument("-h", "--help", action="help", help="Show help message and exit")
    parser.add_argument("-v", "--version", action="version", version=f"ClockTemp {VERSION}")
    parser.add_argument("-c", default="white", help="Foreground color: white (default), black, red, yellow, green, cyan, blue, magenta")
    parser.add_argument("-b", default="default", help="Background color: default (terminal default), white, black, red, yellow, green, cyan, blue, magenta")
    parser.add_argument("-s", "--stopwatch", action="store_true", help="Start directly in stopwatch mode")
    parser.add_argument("-t", "--timer", type=float, nargs="?", const="prompt", default=None, help="Start directly in timer mode (optionally provide duration in minutes, e.g. -t 5)")
    parser.add_argument("-d", "--date", default="mdy", help="Date format: dmy for day/month/year, mdy (default) for month/day/year")
    parser.add_argument("-T", "--time", action="store_true", help="Enable 24-hour clock")
    parser.add_argument("-F", "--fahrenheit", action="store_true", help="Change temperature unit to Fahrenheit")
    parser.add_argument("-B", "--bold", action="store_true", help="Use bold characters")
    parser.add_argument("-S", "--seconds", action="store_true" , help="Show seconds in clock mode")
    parser.add_argument("-P", "--pause", action="store_true", help="Pause timer/stopwatch after reset")
    parser.add_argument("-lat", "--latitude", type=float, help="Latitude [-90, 90] of a given location")
    parser.add_argument("-lon", "--longitude", type=float, help="Longitude [-180, 180] of a given location")
    args = parser.parse_args()
    return validate_args(args, parser)

def validate_args(args, parser):
    # Check mutual exclusivity of stopwatch and timer start modes
    if args.stopwatch and args.timer is not None:
        parser.error("Cannot start with both stopwatch and timer. Choose either -stopwatch (-s) or -timer (-t).")

    # Validate timer duration if provided
    if args.timer is not None and args.timer != "prompt":
        try:
            timer_min = float(args.timer)
            if not math.isfinite(timer_min) or timer_min <= 0:
                parser.error(f"Invalid timer duration: {args.timer}. Must be greater than 0.")
        except ValueError:
            parser.error(f"Invalid timer duration: {args.timer}. Choose a positive number of minutes, e.g. -t 5.")

    # Validate latitude and longitude values
    if args.latitude is not None and not -90 <= args.latitude <= 90:
        parser.error(f"Invalid latitude value [-90, 90]: {args.latitude}")
    if args.longitude is not None and not -180 <= args.longitude <= 180:
        parser.error(f"Invalid longitude value [-180, 180]: {args.longitude}")

    # Valid arguments
    valid_options = {
        "date": {"dmy", "mdy"},
        "c": {"white", "black", "red", "yellow", "green", "cyan", "blue", "magenta"},
        "b": {"default", "white", "black", "red", "yellow", "green", "cyan", "blue", "magenta"}
    }

    # Convert arguments to lowercase to ensure case-insensitivity
    for key in valid_options:
        setattr(args, key, getattr(args, key).lower())

    for key, valid_values in valid_options.items():
        value = getattr(args, key)
        if value not in valid_values:
            parser.error(f"Invalid {key} option: {value}. Choose from {list(valid_values)}")

    return args

class initial_state:
    def __init__(self, stdscr):
        # Initialize variables for clock
        self.last_temp = None                             # Stores the last temperature
        self.last_temp_update = 0                         # Last temperature update time
        self.last_height, self.last_width = stdscr.getmaxyx() # Terminal size
        self.mode = "clock"                               # Default mode

        # Initialize variables for calendar
        self.calendar_year = datetime.now().year          # Calendar current year
        self.calendar_month = datetime.now().month        # Calendar current month

        # Initialize variables for stopwatch
        self.stopwatch_start = time.time()
        self.stopwatch_accumulated = 0
        self.stopwatch_running = False
        self.stopwatch_total_time = 0

        # Initialize variables for timer
        self.timer_input_mode = True                      # Flag to control timer input screen
        self.timer_running = False
        self.timer_total_time = 0
        self.initial_time = 0
        self.timer_start = 0 

def main(stdscr, args):

    state = initial_state(stdscr)

    if args.stopwatch:
        state.mode = "stopwatch"
        state.timer_input_mode = False
    elif args.timer is not None:
        state.mode = "timer"
        if args.timer == "prompt":
            state.timer_input_mode = True
        else:
            minutes = float(args.timer)
            state.timer_total_time = int(minutes * 60)
            state.initial_time = state.timer_total_time
            state.timer_start = time.time()
            state.timer_running = True
            state.timer_input_mode = False

    # Initialize colors
    curses.start_color()
    curses.use_default_colors()
    text_color = Colors.color_map[args.c]
    background_color = Colors.color_map[args.b]
    curses.init_pair(1, text_color, background_color)
    inverted_text_color = background_color if background_color != -1 else curses.COLOR_BLACK
    inverted_background_color = text_color
    curses.init_pair(2, inverted_text_color, inverted_background_color)

    if args.b != "default":
        stdscr.bkgd(" ", curses.color_pair(1))

    curses.curs_set(0)
    stdscr.nodelay(True)

    while True:
        # Wait for input or next second boundary
        now = time.time()
        timeout = 1.0 - (now % 1.0)
        select.select([sys.stdin], [], [], timeout)

        # Process all pending keys
        key = stdscr.getch()
        while key != -1:
            if key in (Keys.q, Keys.Q, Keys.ESC):
                return
            elif key in (Keys.w, Keys.W):
                state.mode = "clock"
                state.timer_input_mode = False
                curses.curs_set(0)
            elif key in (Keys.c, Keys.C):
                state.mode = "calendar"
                state.timer_input_mode = False
                curses.curs_set(0)
            elif key in (Keys.s, Keys.S):
                state.mode = "stopwatch"
                state.timer_input_mode = False
                curses.curs_set(0)
            elif key in (Keys.t, Keys.T):
                state.mode = "timer"
                if state.timer_total_time == 0:
                    state.timer_input_mode = True
            elif key == Keys.QUESTION:
                state.mode = "help"
                state.timer_input_mode = False
            elif key in (Keys.r, Keys.R):
                if state.mode == "stopwatch":
                    state.stopwatch_start = time.time()
                    state.stopwatch_accumulated = 0
                    state.stopwatch_running = not args.pause
                elif state.mode == "timer":
                    state.timer_start = time.time()
                    state.timer_total_time = state.initial_time
                    state.timer_running = not args.pause
            elif key == Keys.SPACE:
                if state.mode == "stopwatch":
                    if state.stopwatch_running:
                        state.stopwatch_accumulated += time.time() - state.stopwatch_start
                        state.stopwatch_running = False
                    else:
                        state.stopwatch_start = time.time()
                        state.stopwatch_running = True
                elif state.mode == "timer" and not state.timer_input_mode:
                    if state.timer_running:
                        state.timer_running = False
                    else:
                        state.timer_start = time.time() - (state.initial_time - state.timer_total_time)
                        state.timer_running = True
            elif state.mode == "calendar" and key in (Keys.LESS, Keys.COMMA):
                state.calendar_month -= 1
                if state.calendar_month < 1:
                    state.calendar_month = 12
                    state.calendar_year -= 1
            elif state.mode == "calendar" and key in (Keys.GREATER, Keys.DOT):
                state.calendar_month += 1
                if state.calendar_month > 12:
                    state.calendar_month = 1
                    state.calendar_year += 1

            key = stdscr.getch()

        stdscr.erase()

        height, width = stdscr.getmaxyx() # Get terminal size
        # Check if the terminal has the minimum requirements for display content
        if not check_window(stdscr, height, width, args):
            time.sleep(0.2)
            continue
        resized = height != state.last_height or width != state.last_width # Check if terminal size has changed
        if resized: # If resized clear terminal to avoid artifacts
            stdscr.clear()
            state.last_height, state.last_width = height, width

        if state.mode == "clock":
            state.last_temp, state.last_temp_update = draw_clock(stdscr, height, width, state, args)
        
        elif state.mode == "calendar":
            draw_calendar(stdscr, height, width, state, args)
        
        elif state.mode == "stopwatch":
            state.stopwatch_accumulated, state.stopwatch_running = draw_stopwatch(stdscr, height, width, state, args)

        elif state.mode == "timer":
            state.timer_total_time, state.initial_time, state.timer_running, state.timer_input_mode = draw_timer(stdscr, height, width, state, args)
            # if timer is over return to clock mode
            if not state.timer_running and state.timer_total_time == 0:
                state.mode = "clock"
                state.timer_input_mode = True

        elif state.mode == "help":  
            help_menu(stdscr, height, width, args)
    
        stdscr.refresh()

if __name__ == "__main__":
    args = parse_args()
    curses.wrapper(main, args)
