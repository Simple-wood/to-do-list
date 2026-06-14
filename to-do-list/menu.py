import pygame
import sys
from button import ClickButton, TickButton, TextArea, TextField
from panel import Panel, TextDisplayPanel
from file_handling import get_file_name, display_error, load_data, store_data
from constants import *

BASE_COOLDOWN_AMOUNT = 4
DELETE_SYMBOL = "X"
NAME_MODE = "name"
TASK_DESCRIPTION_MODE = "description"
NUMBER_OF_ENTRIES_VISIBLE = 3
SLIDER_SIDE_LENGTHS = 40

def add_entry_menu(display, clock, font):
    """Menu for adding a new task entry with name and description."""
    clicked = False 
    remove = False
    running = True

    cooldown = 0
    remove_counter = 0
    cooldown_amount = BASE_COOLDOWN_AMOUNT
    mode = ""

    focus = None

    # Title label for the entry configuration screen
    title_label = font.render("Configure Task", True, GREEN_FONT_COLOUR)

    # Input field for task name
    entry_name = TextField(pygame.Rect(50,100,540,50), (50,100), MAIN_GREY, ACTIVE_GREY, GREEN_FONT_COLOUR, NAME_MODE)
    name_label = font.render("Task Name", True, GREEN_FONT_COLOUR)

    # Input area for task description
    entry_description = TextArea(pygame.Rect(50,225,540,300), (50,225), MAIN_GREY, ACTIVE_GREY, GREEN_FONT_COLOUR, TASK_DESCRIPTION_MODE)
    description_label = font.render("Task Description", True, GREEN_FONT_COLOUR)

    # Back button to cancel entry creation
    back_button = ClickButton(pygame.Rect(50, 560, 150, 50), (50, 560), "Back", MAIN_GREY, ACTIVE_GREY, MAIN_GREY, font, GREEN_FONT_COLOUR, 
                             border_width=5)
    # Submit button to create the entry
    submit_button = ClickButton(pygame.Rect(440, 560, 150, 50), (440, 560), "Submit", MAIN_GREY, ACTIVE_GREY, MAIN_GREY, font, GREEN_FONT_COLOUR, 
                               border_width=5)

    while running:
        display.fill(BACKGROUND_COLOUR)
        mouse_x, mouse_y = pygame.mouse.get_pos()

        # Handle accelerated backspace deletion
        if remove and focus != None:
            cooldown = max(0, cooldown - 1)
            # Measure how long the user has been holding the backspace button
            remove_counter += 1

            if remove_counter % 30 == 0:
                # Increase deletion speed as user holds down the key
                cooldown_amount = max(0, cooldown_amount - 1)

            if cooldown == 0:
                if focus == NAME_MODE:
                    entry_name.remove_character(mode)
                elif focus == TASK_DESCRIPTION_MODE:
                    entry_description.remove_character(mode)

                cooldown = cooldown_amount

        # Handle input field focus
        if entry_name.is_clicked(clicked):
            focus = NAME_MODE
            mode = TYPING_STATE

        elif entry_description.is_clicked(clicked):
            focus = TASK_DESCRIPTION_MODE
            mode = TYPING_STATE

        # Validate and submit entry
        elif submit_button.is_clicked(clicked):
            if entry_name.text_content.strip() == "":
                display_error("Error", "Please enter a name for the entry!")
            else:
                running = False

        elif back_button.is_clicked(clicked):
            return None

        elif clicked:
            mode = ""
            focus = None

        # Draw UI elements
        entry_name.draw_button(display, font, mouse_x, mouse_y, mode, focus)
        entry_description.draw_button(display, font, mouse_x, mouse_y, mode, focus)

        back_button.draw_button(display, mouse_x, mouse_y)
        submit_button.draw_button(display, mouse_x, mouse_y)

        display.blit(title_label, (253, 25))
        display.blit(name_label, (50, 70))
        display.blit(description_label, (50, 195))

        clicked = False

        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left click
                    clicked = True

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    remove = True
                else:
                    # Handle character input (excluding special keys)
                    if event.unicode and event.key not in (pygame.K_RETURN, pygame.K_TAB, pygame.K_KP_ENTER):
                        # Skip input if Ctrl is held
                        if event.mod & pygame.KMOD_CTRL:
                            continue
                        
                        if focus == NAME_MODE:
                            entry_name.add_character(event.unicode, font, mode)
                        elif focus == TASK_DESCRIPTION_MODE:
                            entry_description.add_character(event.unicode, font, mode)

                    # Handle newline in description
                    elif event.key == pygame.K_RETURN:
                        if focus == TASK_DESCRIPTION_MODE:
                            entry_description.add_character("\n", font, mode)
            
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_BACKSPACE:
                    remove = False
                    remove_counter = 0
                    cooldown_amount = BASE_COOLDOWN_AMOUNT

        pygame.display.update()
        clock.tick(CLOCK_TICK_SPEED)
    
    return entry_name.text_content.strip(), entry_description.text_content.strip()

def start_menu(display, clock, font):
    """Main menu screen where user can load, create, or exit."""
    clicked = False
    running = True

    # Title label
    title_label = font.render("Kishal's To-Do Entry", True, GREEN_FONT_COLOUR)
    # Button to load an existing to-do list
    load_file_button = ClickButton(pygame.Rect(70,100,500,100), (70,100), "Load List", MAIN_GREY, ACTIVE_GREY, MAIN_GREY, font, GREEN_FONT_COLOUR, 
                                 border_width=5)
    # Button to create a new to-do list
    new_file_button = ClickButton(pygame.Rect(70,250,500,100), (70,250), "New List", MAIN_GREY, ACTIVE_GREY, MAIN_GREY, font, GREEN_FONT_COLOUR, 
                                border_width=5)
    # Button to exit the application
    exit_button = ClickButton(pygame.Rect(320,400,250,100), (320,400), "Exit", MAIN_GREY, ACTIVE_GREY, MAIN_GREY, font, GREEN_FONT_COLOUR, 
                             border_width=5)
    
    while running:
        display.fill(BACKGROUND_COLOUR)

        mouse_x, mouse_y = pygame.mouse.get_pos()

        # Handle button clicks
        if load_file_button.is_clicked(clicked):
            file_name = get_file_name()
            if file_name != None:
                # Load task data: [titles, descriptions, marked_status]
                data = load_data(file_name)

                if data != None:
                    list_menu(display, clock, font, data[0], data[1], data[2], file_name=file_name)

        elif new_file_button.is_clicked(clicked):
            list_menu(display, clock, font, [], [], [])

        elif exit_button.is_clicked(clicked):
            running = False

        # Draw UI elements
        display.blit(title_label, (210, 25))

        load_file_button.draw_button(display, mouse_x, mouse_y)
        new_file_button.draw_button(display, mouse_x, mouse_y)
        exit_button.draw_button(display, mouse_x, mouse_y)

        clicked = False

        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    clicked = True

        pygame.display.update()
        clock.tick(CLOCK_TICK_SPEED)

def list_menu(display, clock, font, titles_data, descriptions_data, marked_data, file_name=""):
    """Menu for viewing and managing tasks in a to-do list."""
    running = True
    clicked = False
    remove = False

    cooldown = 0
    cooldown_amount = BASE_COOLDOWN_AMOUNT
    remove_counter = 0
    offset = 0

    mode = ""
    # Local copies of the data lists
    titles = titles_data
    descriptions = descriptions_data
    # Tracks which tasks are marked as complete
    ticks = marked_data

    # Positions for task entry display boxes
    positions = []
    # Tick button objects for marking tasks complete
    tick_boxes = []
    start_pos = (45, 195)

    # Create positions and tick buttons for each visible entry
    for i in range(3):
        new_pos = (start_pos[0], start_pos[1] + 90*i)
        positions.append(new_pos)

        # Tick button for marking entry as complete
        tick_button = TickButton(pygame.Rect(new_pos[0] + 310, new_pos[1], 100, 100), (new_pos[0] + 310, new_pos[1]), MAIN_GREY, OFF_GREY, ACTIVE_GREY, 
                             font, GREEN_FONT_COLOUR, border_width=5)
        tick_boxes.append(tick_button)
            

    # Menu title label
    title_label = font.render("To-Do List Title", True, GREEN_FONT_COLOUR)
    name_label = font.render("File Name", True, GREEN_FONT_COLOUR)
    # Input field for the to-do list filename
    name_entry = TextField(pygame.Rect(50, 100, 540, 50), (50,100), MAIN_GREY, ACTIVE_GREY, GREEN_FONT_COLOUR, NAME_MODE, text=file_name)
    # Panel containing the visible task list
    main_panel = Panel(pygame.Rect(start_pos[0],start_pos[1],500,280), start_pos, "", BACKGROUND_COLOUR, ACTIVE_GREY, 5, font, GREEN_FONT_COLOUR)

    # Button to create a new entry
    new_entry_button = ClickButton(pygame.Rect(45, 520, 150, 50), (45,520), "New Task", MAIN_GREY, ACTIVE_GREY, MAIN_GREY, font, 
                                 GREEN_FONT_COLOUR, border_width=5)
    # Button to save the to-do list
    save_button = ClickButton(pygame.Rect(440, 520, 150, 50), (440, 520), "Save", MAIN_GREY, ACTIVE_GREY, MAIN_GREY, font, GREEN_FONT_COLOUR,
                             border_width=5)
    # Button to return to main menu
    back_button = ClickButton(pygame.Rect(243, 520, 150, 50), (243, 520), "Back", MAIN_GREY, ACTIVE_GREY, MAIN_GREY, font, GREEN_FONT_COLOUR, 
                             border_width=5)
    
    while running:
        display.fill(BACKGROUND_COLOUR)
        mouse_x, mouse_y = pygame.mouse.get_pos()

        # Handle accelerated backspace deletion for filename
        if remove and mode == TYPING_STATE:
            cooldown = max(0, cooldown - 1)
            # Track how long user has been holding the backspace button
            remove_counter += 1

            if remove_counter % 30 == 0:
                # Increase deletion speed as user holds down the key
                cooldown_amount = max(0, cooldown_amount - 1)

            if cooldown == 0:
                name_entry.remove_character(mode)

                cooldown = cooldown_amount

        # Handle input field focus
        if name_entry.is_clicked(clicked):
            mode = TYPING_STATE

        # Handle new task creation
        elif new_entry_button.is_clicked(clicked):
            item = add_entry_menu(display, clock, font)
            if item != None:
                titles.append(item[0])
                descriptions.append(item[1])
                ticks.append(False)

        # Handle save action
        elif save_button.is_clicked(clicked):
            file_name = name_entry.text_content.strip()
            if file_name != "":
                store_data(file_name, titles, descriptions, ticks)
            else:
                display_error("Error", "Please enter a file name!")
        
        # Handle back button
        elif back_button.is_clicked(clicked):
            running = False

        elif clicked:
            mode = ""

        # Draw top menu elements
        display.blit(title_label, (245, 25))
        display.blit(name_label, (50, 70))
        name_entry.draw_button(display, font, mouse_x, mouse_y, mode, NAME_MODE)
        new_entry_button.draw_button(display, mouse_x, mouse_y)
        save_button.draw_button(display, mouse_x, mouse_y)
        back_button.draw_button(display, mouse_x, mouse_y)
        main_panel.draw_panel(display)

        # Draw slider if there are more entries than visible
        if len(titles) > NUMBER_OF_ENTRIES_VISIBLE:
            usable_space = main_panel.body.height - (SLIDER_SIDE_LENGTHS + 10)  # account for borders
            slider_x = main_panel.pos[0] + main_panel.body.width

            pygame.draw.rect(display, ACTIVE_GREY, pygame.Rect(slider_x - 5, main_panel.pos[1], 50, main_panel.body.height), 10)
            y_pos = main_panel.pos[1] + int((offset / (len(titles) - 1)) * usable_space)
            pygame.draw.rect(display, GREEN_FONT_COLOUR, pygame.Rect(slider_x, y_pos + 5, SLIDER_SIDE_LENGTHS, SLIDER_SIDE_LENGTHS))

        counter = 0

        # Draw task panels
        for p in range(offset, min(3 + offset, len(titles))):
            pos = positions[counter]
            panel = Panel(pygame.Rect(pos[0], pos[1], 220, 100), pos, titles[p], MAIN_GREY, ACTIVE_GREY, 5, font, GREEN_FONT_COLOUR)
            panel.draw_panel(display)

            counter += 1
    
        counter = 0
        button_pressed = False

        # Draw delete and view buttons for each visible task
        for b in range(offset, min(3 + offset, len(titles))):
            pos = positions[counter]
            # Button to delete the task
            delete_button = ClickButton(pygame.Rect(pos[0] + 215, pos[1], 100, 100), (pos[0] + 215, pos[1]), DELETE_SYMBOL, MAIN_GREY, ACTIVE_GREY, ACTIVE_GREY, 
                                 font, GREEN_FONT_COLOUR, border_width=5)
            
            # Button to view more details about the task
            view_button = ClickButton(pygame.Rect(pos[0] + 400, pos[1], 100, 100), (pos[0] + 400, pos[1]), "More", MAIN_GREY, ACTIVE_GREY, ACTIVE_GREY, 
                                  font, GREEN_FONT_COLOUR, border_width=5)
            
            delete_button.draw_button(display, mouse_x, mouse_y)
            view_button.draw_button(display, mouse_x, mouse_y)

            # Handle delete action
            if delete_button.is_clicked(clicked) and not button_pressed:
                titles.pop(b)
                descriptions.pop(b)
                ticks.pop(b)

                # Adjust offset when deleting entries to keep view centered
                if b == len(titles):
                    offset = max(0, offset - 3)
                elif b == len(titles) - 1:
                    offset = max(0, offset - 2)
                elif b == len(titles) - 2:
                    offset = max(0, offset - 1)

            # Handle view details action
            elif view_button.is_clicked(clicked) and not button_pressed:
                info_menu(display, clock, font, titles[b], descriptions[b])
                button_pressed = True

            counter += 1  
        
        counter = 0
        button_pressed = False

        # Handle tick button interactions
        for t in range(offset, min(3 + offset, len(titles))):
            pos = positions[counter]
            tick_box = tick_boxes[counter]
            tick_box.update_state(ticks[t], font)   

            tick_box.draw_button(display, mouse_x, mouse_y)
            pygame.draw.rect(display, ACTIVE_GREY, pygame.Rect(pos[0] + 325, pos[1] + 13, 70, 70), width=3)

            # Handle tick button click to mark task as complete/incomplete
            if tick_box.is_clicked(clicked) and not button_pressed:
                button_pressed = True
                tick_box.switch_state(font)
                ticks[t] = tick_box.on

            counter += 1

        clicked = False

        # Handle user events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    clicked = True
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    remove = True
                elif event.unicode and event.key not in [pygame.K_RETURN, pygame.K_TAB, pygame.K_KP_ENTER]:
                    # Skip input if Ctrl is held
                    if event.mod & pygame.KMOD_CTRL:
                        continue

                    name_entry.add_character(event.unicode, font, mode)
                # Handle arrow keys to scroll through task list
                elif event.key == pygame.K_DOWN:
                    if(len(titles)) > 3:
                        offset = min(len(titles) - 1, offset + 1)
                elif event.key == pygame.K_UP:
                    if(len(titles) > 3):
                        offset = max(0, offset - 1)

            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_BACKSPACE:
                    remove = False
                    remove_counter = 0
                    cooldown_amount = BASE_COOLDOWN_AMOUNT
            
            # Handle mouse wheel scrolling
            elif event.type == pygame.MOUSEWHEEL:
                if event.y == -1:
                    if(len(titles)) > 3:
                        offset = min(len(titles) - 1, offset + 1)
                
                elif event.y == 1:
                    if(len(titles) > 3):
                        offset = max(0, offset - 1)    

        clock.tick(CLOCK_TICK_SPEED)
        pygame.display.update()

def info_menu(display, clock, font, entry_name, entry_description):
    """Menu for viewing detailed information about a specific task."""
    start_y = 75

    # Check if entry has a description
    valid_description = True
    if entry_description == "":
        valid_description = False

# Back button to return to main list
    back_button = ClickButton(pygame.Rect(245, 580, 150, 50), (245, 580), 
                              "back", MAIN_GREY, ACTIVE_GREY, MAIN_GREY, font,  GREEN_FONT_COLOUR, border_width=5)
    
    # Panel displaying the task name
    name_box = TextDisplayPanel(500, (50, start_y + 50), entry_name, MAIN_GREY, ACTIVE_GREY, 5, font, GREEN_FONT_COLOUR)

    # Panel displaying the task description (if exists)
    if valid_description:
        description_box = TextDisplayPanel(500, (50, name_box.body.bottomleft[1] + 50), entry_description, MAIN_GREY, ACTIVE_GREY, 5, font,
                                           GREEN_FONT_COLOUR)
        limit = (description_box.body.bottomleft[1]) - (490 + 50)
    else:
        limit = (name_box.body.bottomleft[1]) - (490 + 50)

    # Title for the information display
    title_label = font.render("Task Information", True, GREEN_FONT_COLOUR)
    
    offset = 0

    # Determine if content needs scrolling
    if limit < 0:
        scroll = False
    else:
        scroll = True

    start_x = 25

    # Adjust layout if content doesn't need scrolling
    if not scroll:
        start_x = 45
        name_box.update_position((start_x + 25, start_y + 50))
        if valid_description:
            description_box.update_position((start_x + 25, name_box.body.bottomleft[1] + 50))
    else:
        # Create panels to cover the scrollable area
        cover_panel = Panel(pygame.Rect(0,0, SCREEN_WIDTH, start_y), (0,0), "", BACKGROUND_COLOUR, BACKGROUND_COLOUR, 0, font, GREEN_FONT_COLOUR)
        button_panel = Panel(pygame.Rect(start_x, start_y + 490, SCREEN_WIDTH, SCREEN_HEIGHT - (start_y + 490)), (start_x, start_y + 490), "", BACKGROUND_COLOUR, 
                             BACKGROUND_COLOUR, 0, font, GREEN_FONT_COLOUR)

    scroll_border = pygame.Rect(start_x, start_y, 550, 490)

    # Labels for the task name and description
    name_label = font.render("Task Name", True, GREEN_FONT_COLOUR)
    name_label_pos = (start_x + 25, start_y + 20)

    if valid_description:
        description_label = font.render("Task Description", True, GREEN_FONT_COLOUR)
        description_label_pos = (start_x + 25, name_box.body.bottomleft[1] + 20)

    running = True
    clicked = False

    while running:
        display.fill(BACKGROUND_COLOUR)
        mouse_x, mouse_y = pygame.mouse.get_pos()
        
        display.blit(name_label, name_label_pos)
        name_box.draw_panel(display)

        if valid_description:
            display.blit(description_label, description_label_pos)
            description_box.draw_panel(display)

        if scroll:
            cover_panel.draw_panel(display)
            button_panel.draw_panel(display)

            # Draw scroll bar
            pygame.draw.rect(display, OFF_GREY, pygame.Rect((start_x - 5) + scroll_border.width, scroll_border.topleft[1], 50, 490), 10)
            pygame.draw.rect(display, GREEN_FONT_COLOUR, 
                             pygame.Rect(start_x + scroll_border.width, 75 + int((offset / limit) * 440) + 5, SLIDER_SIDE_LENGTHS, 
                                         SLIDER_SIDE_LENGTHS))

        display.blit(title_label, (245, 25))
        pygame.draw.rect(display, OFF_GREY, scroll_border, 5)
        back_button.draw_button(display, mouse_x, mouse_y)

        if back_button.is_clicked(clicked):
            running = False

        clicked = False

        # Handle user events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    clicked = True

            elif event.type == pygame.KEYDOWN:
                if scroll:
                    # Handle scrolling with arrow keys
                    if event.key == pygame.K_DOWN:
                        if offset != limit:
                            offset = min(limit, offset + 10)
                            name_box.update_position((start_x + 25, name_box.pos[1] - 10)) 
                            name_label_pos = (start_x + 25, name_label_pos[1] - 10)

                            if valid_description:
                                description_box.update_position((start_x + 25, description_box.pos[1] - 10))
                                description_label_pos = (start_x + 25, description_label_pos[1] - 10)

                    elif event.key == pygame.K_UP:
                        if offset != 0:
                            offset = max(0, offset - 10)
                            name_box.update_position((start_x + 25, name_box.pos[1] + 10))        
                            name_label_pos = (start_x + 25, name_label_pos[1] + 10)

                            if valid_description:
                                description_box.update_position((start_x + 25, description_box.pos[1] + 10))
                                description_label_pos = (start_x + 25, description_label_pos[1] + 10)  

            # Handle scrolling with mouse wheel
            elif event.type == pygame.MOUSEWHEEL:
                if scroll:
                    if event.y == -1: 
                        if offset != limit:
                            offset = min(limit, offset + 10)
                            name_box.update_position((start_x + 25, name_box.pos[1] - 10)) 
                            name_label_pos = (start_x + 25, name_label_pos[1] - 10)

                            if valid_description:
                                description_box.update_position((start_x + 25, description_box.pos[1] - 10))
                                description_label_pos = (start_x + 25, description_label_pos[1] - 10)

                    elif event.y == 1:  
                        if offset != 0:
                            offset = max(0, offset - 10)
                            name_box.update_position((start_x + 25, name_box.pos[1] + 10))        
                            name_label_pos = (start_x + 25, name_label_pos[1] + 10)

                            if valid_description:
                                description_box.update_position((start_x + 25, description_box.pos[1] + 10))
                                description_label_pos = (start_x + 25, description_label_pos[1] + 10)  

        clock.tick(CLOCK_TICK_SPEED)
        pygame.display.update()