"""
# This file is part of ClockTemp, licensed under the GNU General Public License v3.
# See <https://www.gnu.org/licenses/> for details.
"""

from clock import render_digits, format_clock, format_time
from temperature import get_weather
from cal import render_calendar
from datetime import datetime
from curses.textpad import Textbox, rectangle
from tools import Keys
import curses
import math
import time

# Function to verify minimum width and height for proper content display
MIN_WIDTH = 60
MIN_HEIGHT = 12

def check_window(stdscr, height, width, args):
    if height < MIN_HEIGHT or width < MIN_WIDTH:
        if height >= 1 and width >= 1:
            stdscr.erase()
            msg = f"Terminal too small: min {MIN_WIDTH}x{MIN_HEIGHT} (got {width}x{height})"
            center_highlighted_text(stdscr, height, width, "", msg, height // 2, args)
            stdscr.refresh()
        return False
    return True

# Function to center and highlight text
def center_highlighted_text(stdscr, height, width, text, description, start_y_offset, args):
    # Ensure text is a list to handle multiple lines
    if isinstance(text, str):
        text = [text]

    for i, line in enumerate(text):
        full_line = line + description
        line_width = len(full_line)
        start_x = (width - line_width) // 2

        if start_y_offset + i < height and start_x + line_width <= width:
            stdscr.addstr(start_y_offset + i, start_x, line, curses.color_pair(1) | curses.A_BOLD)
            stdscr.addstr(start_y_offset + i, start_x + len(line), description, curses.color_pair(1) | (curses.A_BOLD if args.bold else curses.A_DIM))

def help_menu(stdscr, height, width, args):
    # Centralize help menu on terminal
    logo = """
    ▟███ ██    ▟███▙ ▟███ ██ ▟█ ██████ ▟███▙ █▙   ▟█ ▟███▙ 
    ██   ██    ██ ██ ██   ███▛    ██   ██ ██ ███ ███ ██ ██ 
    ██   ██    ██ ██ ██   ██ █▙   ██   ██▛▘  ██ █ ██ ████▛ 
    ▜███ ▜████ ▜███▛ ▜███ ██ ██   ██   ▜████ ██   ██ ██    
    """

    logo_start_x = width
    logo_start_y = (height - 12) // 2
    hint_left_start_x = width - 25
    hint_right_start_x = width + 25

    center_highlighted_text(stdscr, height, logo_start_x, logo.splitlines(), "", logo_start_y, args)
    center_highlighted_text(stdscr, height, hint_left_start_x - 1, "W : ", "Clock Mode", logo_start_y + 7, args)
    center_highlighted_text(stdscr, height, hint_right_start_x + 3, "C : ", "Calendar Mode", logo_start_y + 7, args)
    center_highlighted_text(stdscr, height, hint_left_start_x + 3, "S : ", "Stopwatch Mode", logo_start_y + 9, args)
    center_highlighted_text(stdscr, height, hint_right_start_x, "T : ", "Timer Mode", logo_start_y + 9, args)
    center_highlighted_text(stdscr, height, width, "Q / ESC : ", "Close program", logo_start_y + 11, args)

def draw_clock(stdscr, height, width, state, args):
    # Update temperature every 10 minutes
    if time.time() - state.last_temp_update >= 600:
        state.last_temp = get_weather(args.latitude, args.longitude)
        state.last_temp_update = time.time()

    temp = state.last_temp

    # Change temperature unit based on args.fahrenheit
    if temp is None:
        temp_str = ""
    else:
        temp_format = temp * 9/5 + 32 if args.fahrenheit else temp
        unit = "F" if args.fahrenheit else "C"
        temp_str = f"{temp_format:.1f}°{unit}"

    # Change date format based on args.date
    date_format = "%m/%d/%Y" if args.date == "mdy" else "%d/%m/%Y"
    current_date = datetime.today().strftime(date_format)

    date_temp = current_date
    if temp_str:
        date_temp += f" · {temp_str}"

    # Change time format based on args.time and args.seconds
    time_format = "%H:%M" if args.time else "%I:%M"
    current_time = time_format + ":%S" if args.seconds else time_format

    # Add meridiem indicator for 12-hour format based on args.time
    if not args.time:
        meridian = datetime.now().strftime("%p")
        date_temp += f" · [{meridian}]"

    current_time = format_clock(datetime.now(), current_time)
    current_time_lines = render_digits(current_time)

    # Centralize clock, date and temperature on terminal
    clock_start_y = (height - len(current_time_lines)) // 2

    center_highlighted_text(stdscr, height, width, current_time_lines, "", clock_start_y, args)
    center_highlighted_text(stdscr, height, width, "", date_temp, clock_start_y + 6, args)

    return temp, state.last_temp_update

def draw_calendar(stdscr, height, width, state, args):
    # Centralize calendar on terminal
    calendar_lines, calendar_attrs = render_calendar(state.calendar_year, state.calendar_month)
    calendar_height = len(calendar_lines)
    calendar_width = max(len(line) for line in calendar_lines)
    calendar_start_y = (height - calendar_height) // 2 
    calendar_start_x = (width - calendar_width) // 2

    # Centralize hint on terminal
    calendar_hint_start_y = calendar_start_y + calendar_height + 1

    center_highlighted_text(stdscr, height, width + 1, "<             >", "", calendar_hint_start_y, args)
    center_highlighted_text(stdscr, height, width + 1, "", "Prev | Next", calendar_hint_start_y, args)

    for i, line in enumerate(calendar_lines):
        if i < 2:
            # Header
            if calendar_start_y + i < height and calendar_start_x + len(line) <= width:
                center_highlighted_text(stdscr, height, width, "", line, calendar_start_y + i, args)
        else:
            # Current day highlighted
            if calendar_start_y + i < height and calendar_start_x + len(line) <= width:
                x = calendar_start_x
                for j, char in enumerate(line):
                    attr = curses.color_pair(calendar_attrs[i-2][j]) if (i-2) < len(calendar_attrs) and j < len(calendar_attrs[i-2]) else curses.color_pair(1)
                    if x < width:
                        stdscr.addch(calendar_start_y + i, x, char, attr)
                    x += 1

def draw_stopwatch(stdscr, height, width, state, args):
    if state.stopwatch_running:
        state.stopwatch_total_time = int(time.time() - state.stopwatch_start + state.stopwatch_accumulated)
    else:
        state.stopwatch_total_time = int(state.stopwatch_accumulated)

    # Centralize stopwatch message on terminal
    stopwatch_total_time = state.stopwatch_total_time
    time_str = format_time(stopwatch_total_time)
    current_stop_lines = render_digits(time_str)

    # Centralize clock and hints on terminal
    stopwatch_start_y = (height - len(current_stop_lines)) // 2

    center_highlighted_text(stdscr, height, width, current_stop_lines, "", stopwatch_start_y, args)
    center_highlighted_text(stdscr, height, width, "", "Mode : Stopwatch", stopwatch_start_y - 2, args)
    center_highlighted_text(stdscr, height, width, "SPACEBAR : ", "Pause/Resume", stopwatch_start_y + 6, args)
    center_highlighted_text(stdscr, height, width, "R : ", "Reset", stopwatch_start_y + 7, args)

    return state.stopwatch_accumulated, state.stopwatch_running

def draw_timer(stdscr, height, width, state, args):
    try:
        # Screen for inputting timer time
        if state.timer_input_mode and not state.timer_running:

            # Exit from text input screen
            def exit_input(ch):
                if ch == Keys.ESC:
                    raise KeyboardInterrupt
                return ch

            # Create a textbox for timer input
            rect_height = 1
            rect_width = 4
            rect_start_y = (height - rect_height) // 2
            rect_start_x = (width - rect_width - 2) // 2
            rect_end_y = rect_start_y + rect_height + 1
            rect_end_x = rect_start_x + rect_width + 1

            rectangle(stdscr, rect_start_y, rect_start_x, rect_end_y, rect_end_x)

            # Centralize hints on terminal
            center_highlighted_text(stdscr, height, width, "Enter time in minutes", "", rect_start_y - 2, args)
            center_highlighted_text(stdscr, height, width, "ESC : ", "Exit", rect_start_y + 4, args)

            # Create and process text field
            win = curses.newwin(rect_height, rect_width, rect_start_y + 1, rect_start_x + 1)
            box = Textbox(win)
            curses.curs_set(1) # Display cursor
            stdscr.refresh()
            win.refresh()
            box.edit(exit_input)

            # Convert input from minutes to seconds
            try:
                minutes = float(box.gather().strip())
                if not math.isfinite(minutes) or minutes <= 0:
                    state.timer_input_mode = True
                    curses.curs_set(0)
                    return state.timer_total_time, state.initial_time, state.timer_running, state.timer_input_mode

                state.timer_total_time = float(minutes * 60)
                state.initial_time = state.timer_total_time

                state.timer_start = time.time()
                state.timer_running = True
                state.timer_input_mode = False
                curses.curs_set(0)

            except ValueError:
                state.timer_input_mode = False
                curses.curs_set(0)
                return state.timer_total_time, state.initial_time, state.timer_running, state.timer_input_mode

        else:
            # Render timer
            if state.timer_running:
                elapsed = time.time() - state.timer_start
                current_timer = max(0, int(state.initial_time - elapsed))
            else:
                current_timer = state.timer_total_time

            # Timer finished message
            if current_timer == 0:
                state.timer_total_time = 0
                state.timer_running = False
                state.timer_input_mode = True
                stdscr.clear()

                # Centralize end message on terminal
                end_start_y = (height) // 2
                wait_msg = "Returning to clock mode in {} seconds..."

                center_highlighted_text(stdscr, height, width, "Timer finished.", "", end_start_y, args)
                curses.beep()
                for i in range(30):
                    if stdscr.getch() != -1:
                        break
                    center_highlighted_text(stdscr, height, width, "", wait_msg.format(math.ceil((30-i)/10)), end_start_y + 1, args)
                    stdscr.refresh()
                    time.sleep(0.1) # Add delay to show countdown properly
            
            else:
                state.timer_total_time = current_timer

            timer_total_time = state.timer_total_time
            time_str = format_time(timer_total_time)
            current_timer_lines = render_digits(time_str)

            # Centralize timer and hints on terminal
            timer_start_y = (height - len(current_timer_lines)) // 2

            center_highlighted_text(stdscr, height, width, current_timer_lines, "", timer_start_y, args)
            center_highlighted_text(stdscr, height, width, "", "Mode : Timer", timer_start_y - 2, args)
            center_highlighted_text(stdscr, height, width, "SPACEBAR : ", "Pause/Resume", timer_start_y + 6, args)
            center_highlighted_text(stdscr, height, width, "R : ", "Reset", timer_start_y + 7, args)

        return state.timer_total_time, state.initial_time, state.timer_running, state.timer_input_mode

    except (KeyboardInterrupt, curses.error):
        curses.curs_set(0)
        return state.timer_total_time, state.initial_time, state.timer_running, False

