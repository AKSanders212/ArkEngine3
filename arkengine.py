"""
ArkEngine3 Copyright - Aaron Keith Sanders - All Rights Reserved
Author: Aaron Keith Sanders
File: arkengine.py
27 September 2025
"""
import pygame
import pygame_gui
import render

pygame.init()

# Globals
pygame.display.set_caption("ArkEngine3 Tab Test")
window_surface = pygame.display.set_mode((1000, 600))
manager = pygame_gui.UIManager((1000, 600))

clock = pygame.time.Clock()


class ArkEngine:
    """The main class for ArkEngine. Handles all of ArkEngine's system functionality"""

    def __init__(self):
        self.width = 1000
        self.height = 600
        self.manager = pygame_gui.UIManager((self.width, self.height))
        self.ui = render.UI(self.manager)
        self.ui.create_main_screen()
        self.LIGHT_PURPLE = (177, 156, 217)
        self.mainmenubar = self.ui.create_menubar(0, 0, (self.width * 0.10), 25)
        self.tile_window_visible = None

        # Create window and tabbed container INSIDE ArkEngine
        self.tile_window = self.ui.create_window(
            pygame.Rect(50, 50, 600, 400),
            "Tile Editor",
            self.manager,
            "tile_editor"
        )
        self.ui.create_tabbed_window(pygame.Rect(0, 0, 600, 400), self.tile_window)
        self.tile_window.hide()

    def run(self):
        screen = self.ui.screen  # Use the screen already created
        pygame.display.set_caption("ArkEngine3")
        running = True
        clock = pygame.time.Clock()

        while running:
            time_delta = clock.tick(60) / 1000.0
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                # Handle "+" button click
                if event.type == pygame_gui.UI_BUTTON_PRESSED:
                    if event.ui_element == self.ui.add_tab_button:
                        self.ui.add_new_tab()  # Dynamically adds a new tab

                # Handle mainmenubar options
                if event.type == pygame_gui.UI_DROP_DOWN_MENU_CHANGED:
                    if event.ui_element == self.mainmenubar and event.text == "Tile Editor":
                        self.tile_window_visible = not self.tile_window_visible
                        self.tile_window.show() if self.tile_window_visible else self.tile_window.hide()
                    if event.ui_element == self.mainmenubar and event.text == "Import Sprite":
                        pass
                    if event.ui_element == self.mainmenubar and event.text == "Import Tiles":
                        pass
                    if event.ui_element == self.mainmenubar and event.text == "Save":
                        pass
                    if event.ui_element == self.mainmenubar and event.text == "Open":
                        pass
                    if event.ui_element == self.mainmenubar and event.text == "Settings":
                        pass
                    if event.ui_element == self.mainmenubar and event.text == "Close":
                        pass

                self.manager.process_events(event)

            self.manager.update(time_delta)
            screen.fill(self.LIGHT_PURPLE)  # Slightly lighter background to see things better
            self.manager.draw_ui(screen)
            pygame.display.flip()

        pygame.quit()
