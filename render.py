"""
ArkEngine3 Copyright - Aaron Keith Sanders - All Rights Reserved
Author: Aaron Keith Sanders
File: render.py
27 September 2025
"""
import pygame
import pygame_gui
import tkinter as tk
from tkinter import filedialog
import sys

# Inits
pygame.init()

# Globals
WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 600
SELECTOR_MINSIZE = 32
SELECTOR_MAXSIZE = 256


class UI:
    def __init__(self, manager):
        self.manager = manager
        self.screen = None
        self.window = None
        self.label = None
        self.menu = None
        self.button = None
        self.horizontalslider = None
        self.tabbed_container = None
        self.tab_count = 0
        self.add_tab_button = None
        self.menubar = None

    def create_main_screen(self):
        """Creates the main screen"""
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        return self.screen

    def create_window(self, rect, title, manager, id):
        """Creates a new window that contains a rect, title, manager and id"""
        self.window = pygame_gui.elements.UIWindow(
            rect=rect,
            manager=manager,
            window_display_title=title,
            object_id=id
        )
        return self.window

    def create_tabbed_window(self, rect, container):
        """Creates a new tabbed window and a + button to add more tabs"""
        self.tabbed_container = pygame_gui.elements.UITabContainer(
            relative_rect=pygame.Rect(0, 0, rect.width - 20, rect.height - 40),
            manager=self.manager,
            container=container,
            anchors={"left": "left", "top": "top", "right": "right", "bottom": "bottom"}
        )

        self.add_new_tab("Tab 1")

        # Add "+" button to the parent window (not inside tabs)
        button_size = (30, 30)
        button_pos = (rect.width - button_size[0] - 30, 10)  # Adjust position as needed

        self.add_tab_button = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect(button_pos, button_size),
            text="+",
            manager=self.manager,
            container=container,
            object_id="#add_tab_button"
        )

        return self.tabbed_container

    def add_new_tab(self, name=None):
        """Adds a new tab with a panel inside it"""
        self.tab_count += 1
        if name is None:
            name = f"Tab{self.tab_count}"

        # Add the tab and get its panel (container)
        tab_panel = self.tabbed_container.add_tab(name)

        # (Optional) Add more UI elements to tab_panel if needed
        # For example:
        # pygame_gui.elements.UILabel(
        #     relative_rect=pygame.Rect(10, 10, 100, 30),
        #     text="Welcome!",
        #     manager=self.manager,
        #     container=tab_panel
        # )

    def create_button(self, rect, text):
        """Creates a new UI Button"""
        self.button = pygame_gui.elements.UIButton(
            relative_rect=rect,
            text=text,
            manager=self.manager
        )
        return self.button

    def create_label(self, rect, text):
        """Creates a new label"""
        self.label = pygame_gui.elements.UILabel(
            relative_rect=rect,
            text=text,
            manager=self.manager
        )
        return self.label

    def create_menu(self, rect, options, default_option):
        """Creates a drop down menu"""
        self.menu = pygame_gui.elements.UIDropDownMenu(
            options_list=options,
            starting_option=default_option,
            relative_rect=rect,
            manager=self.manager
        )
        return self.menu

    def create_horizontalslider(self, rect, start_val, min_val, max_val):
        """Creates a horizontal slider"""
        self.horizontalslider = pygame_gui.elements.UIHorizontalSlider(
            relative_rect=rect,
            start_value=start_val,
            value_range=(min_val, max_val),
            manager=self.manager
        )
        return self.horizontalslider

    def create_menubar(self, x, y, w, h):
        """Creates a menu bar with File -> Open -> Etc"""
        self.menubar = pygame_gui.elements.UIDropDownMenu(options_list=["File", "Tile Editor", "Import Sprite",
                                                                        "Import Tiles", "Save",
                                                                        "Open", "Settings", "Close"],
                                                          starting_option="File",
                                                          relative_rect=pygame.Rect((x, y), (w, h)),
                                                          manager=self.manager)
        return self.menubar


class Images:
    def __init__(self):
        """Handles loading and rendering images"""
        self.container = None
        self.surface = None

    def load_image(self, path):
        """Loads a new image"""
        pass

    def blit_image(self, image, size=None):
        """Renders an image to the current context"""
        pass
