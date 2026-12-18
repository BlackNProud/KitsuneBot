# This is just an interface to more easily modify the data; it doesn't actually run during stream.

# Initialization
import math, pygame, pyperclip, sys
pygame.init()

# Set up colors.
COLORS = {
    "black": (0, 0, 0),
    "white": (255, 255, 255),
    "red": (255, 0, 0),
    "green": (0, 255, 0),
    "blue": (0, 0, 255),
    "gray": (128, 128, 128)
}
COLOR_BG = {
    True: (39, 13, 1),
    False: (216, 193, 178)
}
COLOR_MENU = {
    True: (68, 35, 32),
    False: (171, 142, 124)
}
COLOR_HOVER = {
    True: (89, 51, 47),
    False: (192, 165, 147)
}
COLOR_ACTIVE = {
    True: (55, 26, 24),
    False: (152, 123, 103)
}
COLOR_TEXT = {
    True: (255, 239, 232),
    False: (21, 8, 0)
}
COLOR_TEXTBOX = {
    True: (56, 34, 24),
    False: (187, 154, 132)
}
COLOR_TEXTBOX_HOVER = {
    True: (86, 66, 58),
    False: (201, 174, 154)
}
COLOR_CHECKBOX = {
    True: (192, 160, 147),
    False: (76, 51, 34)
}
COLOR_CHECKBOX_HOVER = {
    True: (207, 175, 162),
    False: (91, 66, 49)
}
COLOR_GRAY = {
    True: (112, 102, 98),
    False: (92, 84, 80)
}
BUTTON_LENGTH = 24
BUTTON_PADDING = 3
COMMANDS_FUNCTION = 0
COMMAND_TOGGLE_START = 900
COMMAND_DELETE_START = 935
EDITING_CAPTION = "Editing text."
EDITING_TEXT = "Sphinx of black quartz, judge my vow"
EDITING_RESPONSE = [0, 0]
EDITING_PADDING = 60
HOVER = []
MAX_COMMANDS = 12
MEDIUM_HEIGHT = 65
MENU_TABS = ["Commands", "Events", "Timers", "Rewards", "Quotes", "Walkons", "Settings"]
NAME_START = 210
NAME_WIDTH = 150
RESPONSE_START = 370
RESPONSE_WIDTH = 520
SCROLL_Y = 0
SCROLLBAR_X = 990
SCROLL_START = 150
SCROLL_END = 620
SETTINGS_START = 235
SETTINGS_TEXTBOX = 330
SETTINGS_TEXTBOX_WIDTH = 350
SETTINGS_CHECKBOX = 350
SETTINGS_CHECKBOX_START = 263
SWITCH_LENGTH = 65
TEXTBOX_HEIGHT = 30
TEXTBOX_PADDING = 5
WINDOW_SMALLEST = (700, 550)
WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 700
active_section = 0
dark_mode = True
delimiter = "¶"
global_frame = 0
mouse_pos = [None, None]
version = "0.7.6"
# Helper Functions

def loadData():
    # Open the file.
    global DATA_PARSED, BOT_TOKEN, CHANNEL_NAME, BOT_NAME, COMMANDS, EXISTING_COMMANDS, SETTINGS, dark_mode, delimiter 
    with open("data.txt") as file:
        DATA_PARSED = file.read().split("\n")
        print("Data retrieved from data.txt")
        
    BOT_TOKEN = DATA_PARSED[3]
    CHANNEL_NAME = DATA_PARSED[5]
    BOT_NAME = DATA_PARSED[7]
    if DATA_PARSED[7] in ["[Paste your bot name here!]", ""]:
        BOT_NAME = CHANNEL_NAME
    else:
        BOT_NAME = DATA_PARSED[7]
    SETTINGS = []
    settings_string = DATA_PARSED[9]
    for char in settings_string:
        SETTINGS.append(bool(int(char)))
    dark_mode = SETTINGS[0]

    # Load commands dictionary.
    idx = DATA_PARSED.index("%s COMMANDS" % (delimiter)) + 1
    COMMANDS = []
    EXISTING_COMMANDS = []
    while delimiter not in DATA_PARSED[idx]:
        COMMANDS.append([DATA_PARSED[idx], DATA_PARSED[idx+1], eval(DATA_PARSED[idx+2])])
        EXISTING_COMMANDS.append(DATA_PARSED[idx])
        idx += 3

def write(item):
    # Ignore my convoluted methods, I gave up on getting global/local variables to cooperate ;-;
    return "%s\n" % (item)

def saveData():
    # Save the current values to the data.txt file.
    global SETTINGS, delimiter
    save_file = ""
    save_file += write("¶ KitsuneBot v1.0.0")
    save_file += write("¶ Any lines that have \"¶\" at the start should not be deleted; it will break the scripts otherwise.")
    save_file += write("¶ BOT TOKEN")
    save_file += write(BOT_TOKEN)
    save_file += write("¶ CHANNEL NAME")
    save_file += write(CHANNEL_NAME)
    save_file += write("¶ BOT NAME")
    save_file += write(BOT_NAME)
    save_file += write("¶ SETTINGS")
    settings = int(dark_mode)
    save_file += write(settings)
    save_file += write("¶ COMMANDS")
    for command in COMMANDS:
        save_file += write(command[0])
        save_file += write(command[1])
        save_file += write(command[2])
    save_file += write("¶ EVENTS")
    save_file += write("¶ TIMERS")
    save_file += write("¶ QUOTES")
    save_file += write("¶ REWARDS")
    save_file += write("¶ WALKONS")
    save_file += "¶"
    return save_file
    
def cropText(text, length=30):
    if len(text) > length:
        return "%s..." % (text[0:length])
    else:
        return text

def comingSoon():
    coming_soon_header = font_menu.render("Coming Soon!", True, COLOR_TEXT.get(dark_mode))
    center = coming_soon_header.get_rect(center=(WINDOW_WIDTH / 2 + 100, 250))
    screen.blit(coming_soon_header, center)
    coming_soon_caption = font_text.render("The %s feature is still under construction - check back soon!" % (MENU_TABS[active_section]), True, COLOR_TEXT.get(dark_mode))
    screen.blit(coming_soon_caption, (260, 270))

def wrapText(text, chars=50):
    if len(text) == 0:
        return [text]
    words = text.split()
    pos = 0
    wrapped = []
    current_line = ""
    for word in words:
        pos += len(word) + 1
        if len(word) > chars:
            wrapped.append(current_line)
            for i in range(math.ceil(len(word) / chars)):
                wrapped.append(word[i * chars:i * chars + (chars)])
            pos = len(word) % chars + 1
            current_line = "%s " % (wrapped[len(wrapped)-1])
            wrapped.pop(len(wrapped)-1)
        elif pos > chars:
            pos = len(word) + 1
            wrapped.append(current_line)
            current_line = "%s " % (word)
        else:
            current_line += "%s " % (word)
    wrapped.append(current_line)
    if wrapped[0] == "":
        wrapped.pop(0)
    return wrapped

def hovering(x, y, width, height):
    # Given a button's position data, return if the mouse is hovering over it.
    return mouse_pos[0] > x and mouse_pos[0] < x + width and mouse_pos[1] > y and mouse_pos[1] < y + height

def textWindow(value, title, return_section, return_var):
    global EDITING_CAPTION, editable_text, EDITING_RESPONSE, active_section
    EDITING_CAPTION = title
    editable_text = value
    EDITING_RESPONSE = [return_section, return_var]
    active_section = -1

def renderTextBox(text, x, y, width, crop = True):
    # Defines a piece of text that we can edit.
    global TEXTBOX_HEIGHT, TEXTBOX_PADDING, mouse_status
    if crop:
        cutoff = math.floor(width / 10)
    else:
        cutoff = 9999
    if hovering(x, y, width, TEXTBOX_HEIGHT):
        color = COLOR_TEXTBOX_HOVER.get(dark_mode)
    else:
        color = COLOR_TEXTBOX.get(dark_mode)
    pygame.draw.rect(screen, color, (x, y, width, TEXTBOX_HEIGHT))
    text_output = font_text.render(cropText(text, cutoff), True, COLOR_TEXT.get(dark_mode))
    screen.blit(text_output, (x + TEXTBOX_PADDING, y + TEXTBOX_PADDING))

def renderCheckmark(x, y, color):
    pygame.draw.polygon(screen, color, [
        (x - 1, y + 14),
        (x + 8, y + 23),
        (x + 10, y + 23),
        (x + 22, y + 1),
        (x + 18, y - 3),
        (x + 8, y + 17),
        (x + 2, y + 11)
    ])

def renderButton(x, y, width, text, size = 0):
    # Defines a simple button.
    global TEXTBOX_HEIGHT, MEDIUM_HEIGHT, font_text, font_menu
    if size == 0:
        height = TEXTBOX_HEIGHT
        font = font_text
    elif size == 1:
        height = MEDIUM_HEIGHT
        font = font_menu
    
    hover = hovering(x - (width / 2), y - (height / 2), width, height)
    if hover:
        color = COLOR_HOVER.get(dark_mode)
    else:
        color = COLOR_MENU.get(dark_mode)

    pygame.draw.rect(screen, color, (x - (width / 2), y - (height / 2), width, height))
    button_text = font.render(text, True, COLOR_TEXT.get(dark_mode))
    center = button_text.get_rect(center=(x, y))
    screen.blit(button_text, center)

    return hover

def renderCheckBox(x, y, value):
    # Defines a togglable checkmark
    global COLORS, BUTTON_LENGTH, BUTTON_PADDING
    pygame.draw.rect(screen, COLOR_CHECKBOX.get(dark_mode), (x, y, BUTTON_LENGTH, BUTTON_LENGTH))
    pygame.draw.rect(screen, COLOR_BG.get(dark_mode), (x + BUTTON_PADDING, y + BUTTON_PADDING, BUTTON_LENGTH - BUTTON_PADDING * 2, BUTTON_LENGTH - BUTTON_PADDING * 2))
    if value:
        renderCheckmark(x + 2, y + 2, COLOR_TEXTBOX.get(dark_mode))
        renderCheckmark(x, y, COLORS["green"])

def renderDeleteButton(x, y, idx):
    # Defines a button for deleting something.
    global BUTTON_PADDING, BUTTON_LENGTH
    if hovering(x, y, BUTTON_LENGTH, BUTTON_LENGTH):
        color = COLOR_CHECKBOX_HOVER.get(dark_mode)
    else:
        color = COLOR_CHECKBOX.get(dark_mode)
    pygame.draw.polygon(screen, color, [
        (x, y + 5),
        (x + 4, y + 23),
        (x + 19, y + 23),
        (x + 23, y + 5)
    ])
    pygame.draw.polygon(screen, color, [
        (x, y + 1),
        (x, y + 2),
        (x + 23, y + 2),
        (x + 23, y + 1),
        (x + 21, y),
        (x + 2, y)
    ])
    pygame.draw.rect(screen, COLOR_BG.get(dark_mode), (x + 6, y + 10, 2, 8))
    pygame.draw.rect(screen, COLOR_BG.get(dark_mode), (x + 11, y + 10, 2, 8))
    pygame.draw.rect(screen, COLOR_BG.get(dark_mode), (x + 16, y + 10, 2, 8))
    
def emptySection(item):
    # Renders text if there's no content in the section.
    no_data = font_text.render("No %ss saved yet. You should add one!" % (item), True, COLOR_TEXT.get(dark_mode))
    center = no_data.get_rect(center=(WINDOW_WIDTH / 2 + 100, 300))
    screen.blit(no_data, center)
    

def wrapText(text, chars=50):
    if len(text) == 0:
        return [text]
    words = text.split()
    pos = 0
    wrapped = []
    current_line = ""
    for word in words:
        pos += len(word) + 1
        if len(word) > chars:
            wrapped.append(current_line)
            for i in range(math.ceil(len(word) / chars)):
                wrapped.append(word[i * chars:i * chars + (chars)])
            pos = len(word) % chars + 1
            current_line = "%s " % (wrapped[len(wrapped)-1])
            wrapped.pop(len(wrapped)-1)
        elif pos > chars:
            pos = len(word) + 1
            wrapped.append(current_line)
            current_line = "%s " % (word)
        else:
            current_line += "%s " % (word)
    wrapped.append(current_line)
    if wrapped[0] == "":
        wrapped.pop(0)
    return wrapped

def scroll(list, displayed):
    # Allows us to scroll through a list of items.
    global scroll_input
    
# Set up a basic window.
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT),)
pygame.display.set_caption("KitsuneBot Manager 🦊")

# Set up other pygame things.
clock = pygame.time.Clock()
editable_text = ""
font = pygame.font.SysFont(None, 48)
font_text = pygame.font.SysFont(None, 25)
font_menu = pygame.font.SysFont(None, 40)
font_heading = pygame.font.SysFont(None, 80)
img = font.render(editable_text, True, COLOR_TEXT.get(True))
rect = img.get_rect()
rect.topleft = (0, 0)
scroll_input = 0
scroll_y = 0
y_pos = 20
cursor = pygame.Rect(rect.topright, (3, rect.height))

# Set up 

# Main loop.
loadData()
running = True
while running:
    mouse_status = None
    global_frame += 1
    symbol = ""
    scroll_input = 0
    textbox_action = None
    for event in pygame.event.get():
        # Check if we've exited the program.
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_status = True
        elif event.type == pygame.MOUSEBUTTONUP:
            mouse_status = False
        elif event.type == pygame.VIDEORESIZE:
            new_width, new_height = event.size
            if new_width < WINDOW_SMALLEST[0]:
                new_width = WINDOW_SMALLEST[0]
            if new_height < WINDOW_SMALLEST[1]:
                new_height = WINDOW_SMALLEST[1]
            screen = pygame.display.set_mode((new_width, new_height), pygame.RESIZABLE)
        elif event.type == pygame.KEYDOWN:
            # Handles what to do when typing in a text input.
            if event.key == pygame.K_BACKSPACE:
                textbox_action = "delete"
            elif event.key == pygame.K_c and event.mod & pygame.KMOD_CTRL:
                textbox_action = "copy"
            elif event.key == pygame.K_v and event.mod & pygame.KMOD_CTRL:
                textbox_action = "paste"
            else:
                textbox_action = "add"
                symbol = event.unicode
        elif event.type == pygame.MOUSEWHEEL:
            scroll_input = event.y
            SCROLL_Y -= scroll_input
            if SCROLL_Y < 0:
                SCROLL_Y = 0
    pressed_keys = pygame.key.get_pressed()
    if pressed_keys[pygame.K_BACKSPACE]:
        backspace_tick += clock.get_fps() / 60
        if backspace_tick > 30 and math.floor(backspace_tick) % 2 == 1 and active_section == -1:
            textbox_action = "delete"
    else:
        backspace_tick = 0
    if active_section == -1:
        if textbox_action == "add":
            editable_text += symbol
        elif textbox_action == "delete" and len(editable_text)>0:
            editable_text = editable_text[:-1]    
        elif textbox_action == "copy":
            pyperclip.copy(editable_text)    
        elif textbox_action == "paste":
            editable_text += pyperclip.paste()

    # Get FPS for debugging purposes.
    clock.tick(60)
    fps = clock.get_fps()
    fps = round(fps, 1)

    mouse_pos = pygame.mouse.get_pos()

    # Depending on where the mouse is, define if we're hovering over the menu area.
    over_menu = False
    if mouse_pos[0] <= 200:
        y_start = math.floor(mouse_pos[1] / 80) * 80
        if y_start / 80 < len(MENU_TABS):
            over_menu = True

    # Get the current size of the window.
    WINDOW_WIDTH, WINDOW_HEIGHT = screen.get_size()

    # Fill the background.
    screen.fill(COLOR_BG.get(dark_mode))

    # Only render the menu if not actively editing text.
    if active_section > -1:
        # Draw the menu background.
        pygame.draw.rect(screen, COLOR_MENU.get(dark_mode), (0, 0, 200, WINDOW_HEIGHT))
    
        # Draw a faded rectangle on the active section.
        pygame.draw.rect(screen, COLOR_ACTIVE.get(dark_mode), (0, active_section * 80, 200, 80))
    
        # Draw a bright hover rectangle if hovering over a section.
        if over_menu:
            pygame.draw.rect(screen, COLOR_HOVER.get(dark_mode), (0, y_start, 200, 80))

        # Draw a list of each menu section.
        idx = 0
        for tab in MENU_TABS:
            tab_item = font_menu.render(MENU_TABS[idx], True, COLOR_TEXT.get(dark_mode))
            screen.blit(tab_item, (15, 40 + (idx * 80)))
            idx += 1

        # Basic section code.
        # If a button was pressed, render the necessary screen.
        if mouse_status and over_menu:
            active_section = math.floor(y_start / 80)
            COMMANDS_FUNCTION = 0
            SCROLL_Y = 0
        # Render the section title.
        section_title = font_heading.render(MENU_TABS[active_section], True, COLOR_TEXT.get(dark_mode))
        center = section_title.get_rect(center=(WINDOW_WIDTH / 2 + 100, 45))
        screen.blit(section_title, center)

        # Render the version number.
        version_text = font_text.render("KitsuneBot v%s" % (version), True, COLOR_TEXT.get(dark_mode))
        screen.blit(version_text, (20, WINDOW_HEIGHT - 20))
            

    # Render the specific section elements depending on what's necessary.
    if active_section == -1:
        # Used for editing text.

        # Render the section title.
        section_title = font_menu.render(EDITING_CAPTION, True, COLOR_TEXT.get(dark_mode))
        center = section_title.get_rect(center=(WINDOW_WIDTH / 2, 45))
        screen.blit(section_title, center)

        # Render the background.
        pygame.draw.rect(screen, COLOR_TEXTBOX.get(dark_mode), (EDITING_PADDING, 125, WINDOW_WIDTH - EDITING_PADDING * 2, 400))

        # Render the text we're editing.
        text_output = wrapText(editable_text, 47)
        img_data = []
        rect.topleft = (80, 150)
        for word in text_output:
            img = font.render(word, True, COLOR_TEXT.get(dark_mode))
            rect.size=img.get_size()
            cursor.topleft = rect.topright
            screen.blit(img, rect)
            rect.topleft = (rect.topleft[0], rect.topleft[1]+20)
            rect.topright = (rect.topright[0], rect.topright[1]+20)
        if pygame.time.get_ticks() % 1000 > 499:
            pygame.draw.rect(screen, COLOR_TEXT.get(dark_mode), cursor)

        # Render the "Done" button.
        done_editing = renderButton(WINDOW_WIDTH / 2, 640, 150, "Done", 1)

        # Check if we can stop editing yet.
        can_finish = True
        text_action = EDITING_RESPONSE[1]
        error_reason = ""
        if text_action[:2] == "CN":
            command_idx = text_action[2:]
            if len(editable_text) == 0:
                can_finish = False
                error_reason = "Must have a value."
            elif editable_text[0] != "!":
                can_finish = False
                error_reason = "Command is missing \"!\" at the start."
            elif len(editable_text) > 20:
                can_finish = False
                error_reason = "Command name too long."
            elif editable_text in EXISTING_COMMANDS and not EXISTING_COMMANDS.index(editable_text) == command_idx:
                can_finish = False
                error_reason = "Command already exists."
        elif text_action == "NC":
            if len(editable_text) == 0:
                can_finish = False
                error_reason = "Must have a value."
            elif editable_text[0] != "!":
                can_finish = False
                error_reason = "Command is missing \"!\" at the start."
            elif len(editable_text) > 20:
                can_finish = False
                error_reason = "Command name too long."
            elif editable_text in EXISTING_COMMANDS:
                can_finish = False
                error_reason = "Command already exists."
        if not can_finish:
            error_text = font_text.render(error_reason, True, COLORS["red"])
            screen.blit(error_text, (EDITING_PADDING, 550))
        
        if done_editing and mouse_status and can_finish:
            # Go back to the section we were at before.
            active_section = EDITING_RESPONSE[0]
            # Depending on what the pre-stored value is, do different actions to set the text back to what it should be.
            text_action = EDITING_RESPONSE[1]
            if text_action[:2] == "CN":
                # Edit the command name.
                COMMANDS[int(text_action[2:])][0] = editable_text
                EXISTING_COMMANDS[int(text_action[2:])] = editable_text
            elif text_action[:2] == "CR":
                # Edit the command response.
                COMMANDS[int(text_action[2:])][1] = editable_text
            elif text_action == "NC":
                # Add a new command.
                COMMANDS.append([editable_text, "This is the bot response", True])
            elif text_action == "BT":
                # Edit the bot token.
                BOT_TOKEN = editable_text
            elif text_action == "ChN":
                # Edit the channel name.
                CHANNEL_NAME = editable_text
            elif text_action == "BN":
                # Edit the bot name.
                BOT_NAME = editable_text
    elif active_section == 0:
        # Commands.
        HOVER = []
        if len(COMMANDS) == 0:
            emptySection("command")
        else:
            # Render the command headings.
            command_heading = font_text.render("Name", True, COLOR_TEXT.get(dark_mode))
            screen.blit(command_heading, (NAME_START + BUTTON_PADDING, 125))
            command_heading = font_text.render("Response", True, COLOR_TEXT.get(dark_mode))
            screen.blit(command_heading, (RESPONSE_START + BUTTON_PADDING, 125))
            
            # Render the list of commands.
            if SCROLL_Y > len(COMMANDS) - MAX_COMMANDS:
                SCROLL_Y = len(COMMANDS) - MAX_COMMANDS
            i = math.floor(SCROLL_Y)
            if len(COMMANDS) <= MAX_COMMANDS:
                i = 0
                loops = len(COMMANDS)
            else:
                i = math.floor(SCROLL_Y)
                loops = MAX_COMMANDS
                split = (SCROLL_END - SCROLL_START - 100) / (MAX_COMMANDS + 1)
                pygame.draw.line(screen, COLOR_MENU.get(dark_mode), (SCROLLBAR_X, SCROLL_START), (SCROLLBAR_X, SCROLL_END), 8)
                pygame.draw.line(screen, COLOR_HOVER.get(dark_mode), (SCROLLBAR_X, SCROLL_START + SCROLL_Y * split), (SCROLLBAR_X, SCROLL_START + SCROLL_Y * split + 100), 8)
            # for command in COMMANDS:
            y = 150
            for j in range(i, i + loops):
                # Set up variables
                try:
                    command = COMMANDS[j]
                except:
                    command = COMMANDS[len(COMMANDS) - 1]
                idx = COMMANDS.index(command)

                # Check if hovering over any of the buttons.
                hover_data = [
                    hovering(NAME_START, y, NAME_WIDTH, TEXTBOX_HEIGHT),
                    hovering(RESPONSE_START, y, RESPONSE_WIDTH, TEXTBOX_HEIGHT),
                    hovering(COMMAND_TOGGLE_START, y + BUTTON_PADDING, BUTTON_LENGTH, BUTTON_LENGTH),
                    hovering(COMMAND_DELETE_START, y + BUTTON_PADDING, BUTTON_LENGTH, BUTTON_LENGTH)
                ]
                HOVER.append(hover_data)
                
                
                # Render the actual content.
                renderTextBox(command[0], NAME_START, y, NAME_WIDTH, False)
                renderTextBox(command[1], RESPONSE_START, y, RESPONSE_WIDTH)

                # Render the toggle button.
                renderCheckBox(COMMAND_TOGGLE_START, y + BUTTON_PADDING, command[2])
                
                # Render the delete button.
                # pygame.draw.rect(screen, COLORS["gray"], (COMMAND_DELETE_START, y + BUTTON_PADDING, BUTTON_LENGTH, BUTTON_LENGTH))
                renderDeleteButton(COMMAND_DELETE_START, y + BUTTON_PADDING, command)

                # Check if anything in this row was clicked.
                for button in range(len(hover_data)):
                    if hover_data[button] and mouse_status:
                        # Something was clicked.
                        if button == 0:
                            # Command name.
                            textWindow(command[0], "Editing %s Name:" % (command[0]), 0, "CN%s" % (idx))
                        elif button == 1:
                            # Command response.
                            textWindow(command[1], "Editing %s Response:" % (command[0]), 0, "CR%s" % (idx))
                        elif button == 2:
                            # Toggling command on or off.
                            COMMANDS[idx][2] = not COMMANDS[idx][2]
                        elif button == 3:
                            # Deleting command.
                            COMMANDS.pop(idx)
                            EXISTING_COMMANDS.pop(idx)
                i += 1
                y += 40
                        
        # Render the "Add Command" button.
        add_command = renderButton(WINDOW_WIDTH / 2 + 100, 670, 200, "+ New Command...")
        if add_command and mouse_status:
            textWindow("", "Enter Command Name:", 0, "NC")
        
    elif active_section == 1:
        # Events.
        comingSoon()
    elif active_section == 2:
        # Timers.
        comingSoon()
    elif active_section == 3:
        # Rewards.
        comingSoon()
    elif active_section == 4:
        # Quotes.
        comingSoon()
    elif active_section == 5:
        # Walkons.
        comingSoon()
    elif active_section == 6:
        # Settings.
        HOVER_TEXT = []
        HOVER_CHECKBOXES = []

        # Render the settings and text.
        settings_data = {
            0: ["Bot Token", BOT_TOKEN],
            1: ["Username", CHANNEL_NAME],
            2: ["Bot Name", BOT_NAME]
        }

        # Render the text settings.
        for item in range(len(settings_data)):
            y = 115 + 40 * item
            
            settings_text = font_text.render("%s:" % (settings_data[item][0]), True, COLOR_TEXT.get(dark_mode))
            screen.blit(settings_text, (SETTINGS_START, y + BUTTON_PADDING))
            renderTextBox(settings_data[item][1], SETTINGS_TEXTBOX, y, SETTINGS_TEXTBOX_WIDTH)
            hover_data = hovering(SETTINGS_START, y, SETTINGS_TEXTBOX_WIDTH, TEXTBOX_HEIGHT)

            # Check if a text box was clicked.
            if hover_data and mouse_status:
                if item == 0:
                    # Bot token.
                    textWindow(BOT_TOKEN, "Editing Bot Token:", 6, "BT")
                elif item == 1:
                    # Channel name.
                    textWindow(CHANNEL_NAME, "Editing Channel Name:", 6, "ChN")                    
                elif item == 2:
                    # Bot name.
                    textWindow(BOT_NAME, "Editing Bot Name:", 6, "BN")
                    
        dark_mode_text = font_text.render("Dark Mode:", True, COLOR_TEXT.get(dark_mode))
        screen.blit(dark_mode_text, (SETTINGS_START, 270))
        renderCheckBox(SETTINGS_CHECKBOX, SETTINGS_CHECKBOX_START, dark_mode)
        HOVER_CHECKBOXES.append(hovering(SETTINGS_CHECKBOX, SETTINGS_CHECKBOX_START, BUTTON_LENGTH, BUTTON_LENGTH))

        # Check if a checkbox was clicked.
        for checkbox in range(len(HOVER_CHECKBOXES)):
            if HOVER_CHECKBOXES[0] and mouse_status:
                # Checkbox was clicked.
                if checkbox == 0:
                    dark_mode = not dark_mode
   
    # Update the screen.
    pygame.display.update()

save_file = saveData()
pygame.quit()
with open("data.txt", "w") as file:
    file.write(save_file)
sys.exit()

# Credit to curlconverter on GitHub for the curl-to-python converter

# https://www.geeksforgeeks.org/python/pygame-tutorial/
# https://pypi.org/project/requests/2.7.0/
# https://curlconverter.com/python/
