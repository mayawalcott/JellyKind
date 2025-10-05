from kivy.uix.floatlayout import FloatLayout
from kivymd.app import MDApp
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.lang import Builder
from kivy.uix.image import Image
from kivy.uix.floatlayout import FloatLayout
from kivymd.uix.button import MDRectangleFlatButton, MDFlatButton
from file_helpers import username_helper, screen_helper
from kivymd.uix.dialog import MDDialog
from kivymd.uix.toolbar import MDTopAppBar, MDBottomAppBar
from kivymd.uix.navigationdrawer import MDNavigationDrawer
from kivymd.uix.list import OneLineListItem
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.datatables import MDDataTable
from kivymd.uix.label import MDLabel
from kivy.uix.scrollview import ScrollView

# how many pixels you want the colum to have
from kivy.metrics import dp

class MenuScreen(Screen):
    pass

class ProfileScreen(Screen):
    pass

class NavigationDrawer(Screen):
    pass

class DataScreen(Screen):
    pass

class ThreatsScreen(Screen):
    pass

class JellyKind(MDApp):
    # Creates root widget/sets up interface (i.e. labels) which will include subwidgets i.e. BoxLayout
    def show_dialog(self, obj):
        '''
import kivymd as kivymd

Creating a way to close the dialog box after opening it without having to hit
           x on the window multiple times'''

        if self.username.text == "":
            username_validation = "Please enter your preferred name to continue"
        else:
            username_validation = "Welcome " + self.username.text + " to jellykind!"

        # Connecting the buttons to their functions that I have created, calling close_dialog
        close_button = MDFlatButton(text='Close', on_release=self.close_dialog)
        more_button = MDFlatButton(text='More', on_press=self.display_toolbar)


        # Displaying validation
        self.dialog = MDDialog(title='Name Verification', text=username_validation,
                               pos_hint={'size_hint_x': 0.8, 'size_hint_y': 1},
                               buttons=[close_button, more_button])

        # Referencing a variable of another method means putting self. in front of it
        self.dialog.open()

    def close_dialog(self, obj):
        '''Close the dialog box'''
        if hasattr(self, 'dialog') and self.dialog:
            self.dialog.dismiss()
            self.dialog = None

    def welcome_screen(self, obj):
        '''Switch to profile screen'''
        self.root.current = 'profile'
        self.close_dialog(None)

    def display_toolbar(self,obj):
        # switch to profile screen, creating a toolbar and adding it
        self.root.current = 'profile'

        layout = FloatLayout()
        image_jelly = Image(
            source='kidsjelly.jpg',
            size_hint=(0.6,0.6),
            pos_hint={'center_x':0.5,'center_y':0.5}
        )

        layout.add_widget(image_jelly)
        self.profile_screen.add_widget(layout)

        self.profile_screen.toolbar = MDTopAppBar(pos_hint = {'center_x': 0.5,'center_y': 0.95})
        self.profile_screen.toolbar.title='jellykind'
        self.profile_screen.toolbar.left_action_items = [["menu", lambda x: self.toggling_drawer()]]
        self.profile_screen.toolbar.right_action_items =[["coffee", lambda x: self.coffee_icon(None)]]


        self.profile_screen.add_widget(self.profile_screen.toolbar)

        bottom_toolbar = MDBottomAppBar()

        '''bottom_toolbar.title ='help'awer(None))
        bottom_toolbar.add_widget(coffee_icon)

        coffee_icon = MDFlatButton(text="coffee", icon="coffee", on_release=lambda x: self.navigation_dr
        'bottom_toolbar.left_action_items = [["coffee", lambda x: self.navigation_drawer(None)]]'''

        # adding all of our widgets to our toolbar so that we are able to see them
        self.profile_screen.add_widget(bottom_toolbar)

        self.close_dialog(None)

        #  previous error it already has a parent <Screen name='profile'> added an if statement to see if it already has
        if not self.nav_d.parent:
            # adding a navigation drawer if not already added
            self.profile_screen.add_widget(self.nav_d)

        # closing the navigation drawer after adding
        self.nav_d.set_state("close")

    def coffee_icon(self, obj):
        print("Thank you for supporting my (Maya Walcott's)"
              "first attempt at developing a mobile application! I learned a lot"
              "about application building and about jellyfish")

    def navigation_drawer(self):
        # giving navigation drawer functionality
        drawer = MDNavigationDrawer()

        '''ScrollView manages the position of its children; it makes my OneLineListItems 
        appear at the top rather than bottom up '''
        scroll = ScrollView()

        contents_drawer = MDBoxLayout(orientation='vertical', size_hint_y=None, spacing=10, padding=10)
        contents_drawer.bind(minimum_height=contents_drawer.setter('height'))

        contents_drawer.add_widget(OneLineListItem(text="Menu", on_press=lambda x: self.switch_menu()))
        contents_drawer.add_widget(OneLineListItem(text="Profile", on_press=lambda x: self.switch_profile()))
        contents_drawer.add_widget(OneLineListItem(text="Jellyfish Biology", on_press=lambda x: self.switch_biology()))
        contents_drawer.add_widget(OneLineListItem(text="Abundance Table", on_press=lambda x: self.switch_data()))
        contents_drawer.add_widget(OneLineListItem(text="Threats", on_press=lambda x: self.switch_threats()))
        contents_drawer.add_widget(OneLineListItem(text="Game", on_press=lambda x: self.switch_usergame()))

        scroll.add_widget(contents_drawer)
        drawer.add_widget(scroll)

        # self.switch_menu()

        return drawer

    def toggling_drawer(self):
        if self.nav_d.state == "open":
            self.nav_d.set_state("close")

        else:
            self.nav_d.set_state("open")

    def switch_menu(self):
        self.root.current = 'menu'

    def switch_profile(self):
        self.root.current = 'profile'

    def switch_biology(self):
        self.root.current = 'biology'

    def switch_data(self):
        self.root.current = 'data'

    def switch_threats(self):
        self.root.current = 'threats'

    def switch_usergame(self):
        self.root.current = 'game'

    def build(self):
        """Creating a screen manager to handle multiple screens
        Think of a screen as my application window"""

        screen_manager = ScreenManager()

        # screen creation
        menu_screen = MenuScreen(name='menu')
        profile_screen = ProfileScreen(name='profile')
        data_table_screen = DataScreen(name='data')
        threat_screen = ThreatsScreen(name='threats')

        root = FloatLayout(size_hint=(1, 1))

        threat_scroll = ScrollView(
            size_hint=(1, 0.7),
            pos_hint={'top': 1}
        )
        threat_layout = MDBoxLayout(orientation='vertical',
                                    padding=10,
                                    spacing=10,
                                    size_hint_y=None)
        # need to bind so that kivy knows how tall the layout is to scroll properly!
        threat_layout.bind(minimum_height=threat_layout.setter('height'))

        label_for_threats = MDLabel(
            text=(
                "Threats to Jellyfish Population\n\n"
                "1. Changes in our climate\n"
                "2. Pollution\n"
                "3. Habitat loss\n"
                "4. Overfishing\n"
                "\n"
                "Why are Jellyfish important?\n\n"
                "Jellyfish are super helpful! In our ocean's food chain they eat little animals called zooplankton "
                "which keeps our oceans balanced. They keep the water clean by getting rid of toxins and excess "
                "nutrients!"
            ), theme_text_color="Primary", size_hint_y=None, height=dp(200)
        )

        threat_layout.add_widget(label_for_threats)

        threat_back_button = MDFlatButton(text="<-- back", on_release=self.display_toolbar)
        threat_layout.add_widget(threat_back_button)

        threat_scroll.add_widget(threat_layout)
        root.add_widget(threat_scroll)

        image_jelly = Image(
            source='swimjelly.jpg',
            size_hint=(1, 0.3),
            allow_stretch=True,
            keep_ratio=True,
            pos_hint={'y': 0}
        )
        root.add_widget(image_jelly)

        threat_screen.add_widget(root)

        # low presence of main species in Chesapeake in 2024 accounting for low number of people stung during peak
        table = MDDataTable(
            size_hint=(0.9, 0.6),
            pos_hint={'center_x': 0.5, 'center_y': 0.5},
            column_data=[
                ("State", dp(30)),
                ("Jellyfish Abundance During Peak Season", dp(30))
            ],
            row_data=[
                ("Virginia", "10,000-100,000"),
                ("Florida", "1,500-2,500"),
                ("Hawaii", "1,188-1,584"),
                ("Alaska", "10,000-240,000"),
                ("Missouri", "10,000-100,000")
            ])
        back_button = MDFlatButton(text='<-- back', on_release=self.display_toolbar)
        data_table_screen.add_widget(table)
        data_table_screen.add_widget(back_button)

        # adding our screens to our screen manager
        screen_manager.add_widget(menu_screen)
        screen_manager.add_widget(profile_screen)
        screen_manager.add_widget(data_table_screen)
        screen_manager.add_widget(threat_screen)

        # when our show button is clicked, it navigates to the show_dialog function
        self.theme_cls.primary_palette = "Blue"
        button = MDRectangleFlatButton(text='show', pos_hint={'center_x': 0.44, 'center_y': 0.41},
                                       on_release=self.show_dialog)
        button2 = MDRectangleFlatButton(text='skip login', pos_hint={'center_x': 0.55, 'center_y': 0.41},
                                        on_release=self.display_toolbar)

        # load the username field from the helper file
        self.username = Builder.load_string(username_helper)

        # adding these specifically to the menu screen
        menu_screen.add_widget(self.username)
        menu_screen.add_widget(button)
        menu_screen.add_widget(button2)

        self.profile_screen = profile_screen
        self.nav_d = self.navigation_drawer()
        return screen_manager


# Run the app
JellyKind().run()
