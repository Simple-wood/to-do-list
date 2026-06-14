import pygame

MARK_SYMBOL = "*"

class Button:
    def __init__(self, rect, pos, text, colour, active_colour, font_colour, border_radius=0):
        self.button = rect
        self.pos = pos
        # Text displayed on the button
        self.text = text
        self.colour = colour
        # Color when mouse hovers over the button
        self.active_colour = active_colour
        # Tracks whether the mouse is hovering over this button
        self.active = False
        self.font_colour = font_colour
        self.border_radius = border_radius

    def draw_button(self, display, mouse_x, mouse_y):
        # Update hover state and draw the button
        self.active_button(mouse_x, mouse_y)

        # Change color if button is active (hovered)
        if self.active:
            current_colour = self.active_colour
        else:
            current_colour = self.colour

        pygame.draw.rect(display, current_colour, self.button, border_radius=self.border_radius)
        
    def active_button(self, mouse_x, mouse_y):
        # Checks if the user is hovering over a button or not
        if self.button.collidepoint(mouse_x, mouse_y):
            self.active = True
        else:
            if self.active:
                self.active = False

    def is_clicked(self, clicked):
        if self.active and clicked:
            return True
        
        return False
    
class ClickButton(Button):
    def __init__(self, rect, pos, text, colour, active_colour, border_colour, font, font_colour, border_radius=0, border_width=0):
        super().__init__(rect, pos, text, colour, active_colour, font_colour, border_radius)
        # Pre-rendered font object for the button text
        self.display_text = font.render(self.text, True, self.font_colour)
        self.border_colour = border_colour
        self.border_width = border_width

    def draw_button(self, display, mouse_x, mouse_y):
        super().draw_button(display, mouse_x, mouse_y)
        
        if self.border_width > 0:
            pygame.draw.rect(display, self.border_colour, self.button, width=self.border_width, border_radius=self.border_radius)

        self.centre_text(display)

    def centre_text(self, display):
        # Calculate the offsets to center the text within the button
        text_width, text_height = self.display_text.get_size()
        x_offset = (self.button.width - text_width) // 2
        y_offset = (self.button.height - text_height) // 2
        centre_pos = (self.pos[0] + x_offset, self.pos[1] + y_offset)

        display.blit(self.display_text, centre_pos)

class TickButton(ClickButton):
    def __init__(self, rect, pos, colour, active_colour, border_colour, font, font_colour, border_radius=0, border_width=0, text=""):
        super().__init__(rect, pos, text, colour, active_colour, border_colour, font, font_colour, border_radius, border_width)
        # Tracks whether this tick button is currently marked/checked
        self.on = False     

    def switch_state(self, font):
        # Toggle the tick state and update the display text accordingly
        self.on = not self.on
        # For tick buttons, display either the mark symbol or empty string

        if self.on:
            self.text = MARK_SYMBOL
        else:
            self.text = ""

        self.display_text = font.render(self.text, True, self.font_colour)

    def update_state(self, state, font):
        # Updates the state to the passed true/false value and updates the marker accordingly
        self.on = state

        if self.on:
            self.text = MARK_SYMBOL
        else:
            self.text = ""

        self.display_text = font.render(self.text, True, self.font_colour)

class TextField(Button):
    def __init__(self, rect, pos, colour, active_colour, font_colour, field_id, border_radius=0, text=""):
        super().__init__(rect, pos, text, colour, active_colour, font_colour, border_radius)
        # Stores the actual text content being typed by the user
        self.text_content = text
        # Offset to handle text overflow horizontally
        self.text_offset = 0
        # Unique identifier for this text field
        self.id = field_id

    def draw_button(self, display, font, mouse_x, mouse_y, mode, focus):
        super().draw_button(display, mouse_x, mouse_y)

        if mode == "typing" and focus == self.id:
            if len(self.text) == 0:
                self.text = "|"
            elif self.text[-1] != "|":
                self.text = self.text + "|"
        elif self.text and self.text[-1] == "|":
            self.text = self.text[:-1]

        display_text = font.render(self.text, True, self.font_colour)
        self.centre_text_vertically(display, display_text)

    def centre_text_vertically(self, display, display_text):
        y_offset = (self.button.height - display_text.get_height()) // 2

        centre_pos = (self.pos[0] + 15, self.pos[1] + y_offset) # centres text vertically 

        display.blit(display_text, centre_pos)

    def add_character(self, character, font, mode):
        if mode == "typing":
            self.text_content = self.text_content + character
            
            if(font.size(self.text_content)[0] >= self.button.width - 30):
                self.text_offset += 1
            
            self.text = self.text_content[self.text_offset:] + "|"

    def remove_character(self, mode):
        if mode == "typing":
            self.text_offset = int(max(0, self.text_offset - 1))
            self.text_content = self.text_content[:-1]

            self.text = self.text_content[self.text_offset:] + "|"
    
class TextArea(Button):
    def __init__(self, rect, pos, colour, active_colour, font_colour, field_id, border_radius=0):
        super().__init__(rect, pos, "", colour, active_colour, font_colour, border_radius)
        # Stores the actual text content being typed by the user
        self.text_content = ""
        # Offset to handle text overflow in the vertical direction
        self.text_offset = 0
        # Stores individual lines of text for rendering
        self.text_display = []
        # Unique identifier for this text area
        self.id = field_id

    def draw_button(self, display, font, mouse_x, mouse_y, mode, focus):
        super().draw_button(display, mouse_x, mouse_y)

        # Render visible lines of text, accounting for vertical offset
        for i in range(self.text_offset, len(self.text_display)):
            text_to_screen = font.render(self.text_display[i], True, self.font_colour)
            display.blit(text_to_screen, (self.pos[0] + 10, self.pos[1] + 30 * (i - self.text_offset) + 10))

        if mode == "typing" and focus == self.id:
            if len(self.text) == 0:
                self.text = "|"
            elif self.text[-1] != "|":
                self.text = self.text + "|"
        elif self.text and self.text[-1] == "|":
            self.text = self.text[:-1]

        text = font.render(self.text, True, self.font_colour)
        display.blit(text, (self.pos[0] + 10, self.pos[1] + 30 * (len(self.text_display) - self.text_offset) + 10))

    def add_character(self, character, font, mode):
        # Handle typed character input and text wrapping
        if mode == "typing":
            self.text_content = self.text_content + character
            if character != '\n':
                self.text = self.text[:-1] + character

            # Handle line wrapping when text exceeds width or user presses Enter
            if font.size(self.text)[0] > self.button.width - 30 or character == '\n':
                # Remove the newly added character and store the completed line
                tmp = self.text[:-1]
                if character not in [" ", '\n'] and tmp[-1] != " ":
                    tmp = tmp + "-"
                    
                self.text_display.append(tmp)

                if character != '\n':
                    self.text = character
                else:
                    self.text = ""

                if (30 * len(self.text_display) + 10) > self.button.height - 30:
                    self.text_offset += 1

            self.text = self.text + '|'
        
    def remove_character(self, mode):
        # Handle backspace key to remove characters
        if mode == "typing":
            self.text_content = self.text_content[:-1]
            self.text = self.text[:-2]

            # If current line is empty and there are previous lines, go back to last line
            if not(self.text) and len(self.text_display) > 0:
                self.text = self.text_display.pop()
                self.text_offset = max(0, self.text_offset - 1)

            # Remove hyphen used for line wrapping
            if self.text and self.text[-1] == "-":
                self.text = self.text[:-1]

            self.text = self.text + '|'