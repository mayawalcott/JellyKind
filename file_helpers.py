# listing attributes
username_helper = '''
MDTextField:
    hint_text: "Please enter your name"
    helper_text: "this will help us greet you more personally!"
    pos_hint: {'center_x': 0.5, 'center_y': 0.5}
    size_hint_x: None
    width: 300
'''

'''listing attributes for screen helper. this will be used 
to create buttons and display different screens

<> means we are defining a class but we need to do so outside of our screen_helper'''

screen_helper = '''
ScreenManager: 
    MenuScreen:
    ProfileScreen: 
    NavigationDrawer:

<MenuScreen>: 
    name: 'menu'
    BoxLayout:
        orientation: 'vertical'
        MDRectangleFlatButton:
            text: 'profile'
            pos_hint: {'center_x': 0.5, 'center_y': 0.5}
            on_press: root.current = 'profile'

<ProfileScreen>: 
    BoxLayout:
        orientation: 'vertical'
        MDTopAppBar: 
            title: 'jellykind'
            left_action_items: [["menu",lambda x: self.app.navigation_drawer()]]
            right_action_items: [["clock",lambda x: self.app.navigation_drawer()]]
        MDLabel: 
            text: 'Hello World'
            halign: 'center'
        MDBottomAppBar: 
            title: 'help'
            left_action_items: [["coffee", lambda x: navigation_drawer.toggle_navigation_drawer()]]

<NavigationDrawer>:
    BoxLayout:
        orientation: 'vertical'
        MDTopAppBar: 
            title: 'jellykind'
            left_action_items: [["menu",lambda x: self.app.navigation_drawer()]]
        
        MDNavigationDrawer:
        id: navigation_drawer()
        
        
'''
