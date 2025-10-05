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
ui = render.UI(manager)
ui.create_main_screen()

# Create a UIWindow
scene_window = ui.create_window(pygame.Rect(100, 100, 600, 400), "Scene Editor", manager, "main_window")

# Create the tabbed container inside the window
ui.create_tabbed_window(pygame.Rect(0, 0, 600, 400), scene_window)


class ArkEngine:
    def __init__(self):
        self.manager = pygame_gui.UIManager((1000, 600))
        self.ui = render.UI(self.manager)
        self.ui.create_main_screen()
        self.LIGHT_PURPLE = (177, 156, 217)

        # Create window and tabbed container INSIDE ArkEngine
        self.window = self.ui.create_window(
            pygame.Rect(100, 100, 600, 400),
            "Scene Editor",
            self.manager,
            "main_window"
        )
        self.ui.create_tabbed_window(pygame.Rect(0, 0, 600, 400), self.window)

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

                self.manager.process_events(event)

            self.manager.update(time_delta)
            screen.fill(self.LIGHT_PURPLE)  # Slightly lighter background to see things better
            self.manager.draw_ui(screen)
            pygame.display.flip()

        pygame.quit()
