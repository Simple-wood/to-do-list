import pygame

class Panel:
    """A rectangular panel with text and borders for displaying information."""
    
    def __init__(self, rect, pos, text, colour, border_colour, border_width, font, font_colour):
        self.body = rect
        self.width = rect.width
        self.height = rect.height
        self.pos = pos
        self.text = text
        self.colour = colour
        self.border_colour = border_colour
        self.border_width = border_width
        self.font_colour = font_colour

        self.setup(font)

    def setup(self, font):
        """Prepare the text for display by truncating if too long."""
        if self.text != "":
            text_buffer = ""

            # Build text string until it exceeds panel width
            for i in range(len(self.text)):
                text_buffer += self.text[i]

                # Truncate with ellipsis if text is too wide
                if(font.size(text_buffer)[0] > self.body.width - 50):
                    text_buffer = text_buffer[:-1]
                    text_buffer += "..."
                    break
        
            self.text = text_buffer

        # Pre-render the text for faster drawing
        self.display_text = font.render(self.text, True, self.font_colour)

    def __centre_text_vertically(self, display, display_text):
        """Center text vertically within the panel."""
        y_offset = (self.body.height - display_text.get_height()) // 2
        centre_pos = (self.pos[0] + 15, self.pos[1] + y_offset) 

        display.blit(display_text, centre_pos)

    def draw_panel(self, display):
        """Draw the panel with background, border, and text."""
        pygame.draw.rect(display, self.colour, self.body)
        pygame.draw.rect(display, self.border_colour, self.body, self.border_width)
        
        self.__centre_text_vertically(display, self.display_text)

    def update_position(self, pos):
        """Update the panel's position and adjust the rectangle."""
        self.pos = pos

        self.body = pygame.Rect(self.pos[0], self.pos[1], self.width, self.height)

class TextDisplayPanel(Panel):
    """Panel that displays multi-line text with automatic wrapping."""
    
    def __init__(self, width, pos, text, colour, border_colour, border_width, font, font_colour):
        self.pos = pos
        self.text = text
        self.colour = colour
        self.border_colour = border_colour
        self.border_width = border_width
        self.font_colour = font_colour

        # Store individual lines and their pre-rendered text
        self.text_display = []
        self.rows = []
        self.width = width

        self.setup(font)

        self.body = pygame.Rect(pos[0], pos[1], self.width, self.height)

    def setup(self, font):
        """Wrap text into lines that fit within the panel width."""
        buffer = ""

        # Process each character and handle line wrapping
        for character in self.text:
            if character == '\n':
                # Handle explicit newlines
                self.text_display.append(buffer)
                buffer = ""
                continue

            buffer += character

            # Wrap to next line if text exceeds width
            if font.size(buffer)[0] > self.width - 35:
                tmp = buffer[:-1]

                # Add hyphen for mid-word wrapping
                if buffer[-1] != " ":
                    tmp += "-"

                self.text_display.append(tmp)
                buffer = buffer[-1]

        # Add any remaining text
        self.text_display.append(buffer)
        # Calculate the height based on number of lines
        self.height = 30 * len(self.text_display) + 10

        self.create_text_renderings(font)

    def create_text_renderings(self, font):
        """Pre-render each line of text for faster drawing."""
        for line in self.text_display:
            rendering = font.render(line, True, self.font_colour)
            self.rows.append(rendering)

    def draw_panel(self, display):
        """Draw the multi-line text panel."""
        pygame.draw.rect(display, self.colour, self.body)
        pygame.draw.rect(display, self.border_colour, self.body, self.border_width)

        # Draw each line of text with proper spacing
        for i in range(len(self.rows)):
            display.blit(self.rows[i], (self.pos[0] + 15, self.pos[1] + (30 * i) + 10))