from CommonClient import CommonContext, server_loop
import asyncio

import logging
from Utils import init_logging
init_logging("BubbleBobblePasswordToolCtx", exception_logger="Client")
logger = logging.getLogger("Client")

class BubbleBobblePasswordToolCtx(CommonContext):
    game = "Bubble Bobble"
    items_handling = 0b111
    want_slot_data = True
    from .client import levelcheck
    from .levels import database

    async def server_auth(self, password_requested: bool = False):
        if password_requested and not self.password:
            _ = await super().server_auth(password_requested)
        await self.get_username()
        await self.send_connect()

    def make_gui(self):
        ui = super().make_gui()

        class BubbleBobblePasswordToolManager(ui):
            # Window title
            base_title = "Bubble Bobble Password Tool"

            def build(self_inner):
                # This creates the default AP client layout
                container = super().build()

                # Mess with this stuff to change the contents of the Password Tool tab
                from kivy.uix.gridlayout import GridLayout
                from kivymd.uix.label import MDLabel
                from kivy.uix.button import Button

                #####NEW IDEA
                #just build the whole fucking grid at the beginning
                #enable/disable buttons on connect and update
                #each one will require a definition for the button and a separate definition for the command because python and/or kivy fucking sucks
                #review how to use partial() or lambda to do this

                self_inner.levelsgui = GridLayout(cols=7)
                self_inner.supersgui = GridLayout(cols=7)

                self_inner.allbuttons = {}

                level01button = Button(text='Level 01')
                self_inner.allbuttons['Level 01'] = level01button
                super01button = Button(text='Super 01')
                self_inner.allbuttons['Super 01'] = super01button
                level02button = Button(text='Level 02')
                self_inner.allbuttons['Level 02'] = level02button
                super02button = Button(text='Super 02')
                self_inner.allbuttons['Super 02'] = super02button
                level03button = Button(text='Level 03')
                self_inner.allbuttons['Level 03'] = level03button
                super03button = Button(text='Super 03')
                self_inner.allbuttons['Super 03'] = super03button
                level04button = Button(text='Level 04')
                self_inner.allbuttons['Level 04'] = level04button
                super04button = Button(text='Super 04')
                self_inner.allbuttons['Super 04'] = super04button
                level05button = Button(text='Level 05')
                self_inner.allbuttons['Level 05'] = level05button
                super05button = Button(text='Super 05')
                self_inner.allbuttons['Super 05'] = super05button
                level06button = Button(text='Level 06')
                self_inner.allbuttons['Level 06'] = level06button
                super06button = Button(text='Super 06')
                self_inner.allbuttons['Super 06'] = super06button
                level07button = Button(text='Level 07')
                self_inner.allbuttons['Level 07'] = level07button
                super07button = Button(text='Super 07')
                self_inner.allbuttons['Super 07'] = super07button
                level08button = Button(text='Level 08')
                self_inner.allbuttons['Level 08'] = level08button
                super08button = Button(text='Super 08')
                self_inner.allbuttons['Super 08'] = super08button
                level09button = Button(text='Level 09')
                self_inner.allbuttons['Level 09'] = level09button
                super09button = Button(text='Super 09')
                self_inner.allbuttons['Super 09'] = super09button
                level10button = Button(text='Level 10')
                self_inner.allbuttons['Level 10'] = level10button
                super10button = Button(text='Super 10')
                self_inner.allbuttons['Super 10'] = super10button
                level11button = Button(text='Level 11')
                self_inner.allbuttons['Level 11'] = level11button
                super11button = Button(text='Super 11')
                self_inner.allbuttons['Super 11'] = super11button
                level12button = Button(text='Level 12')
                self_inner.allbuttons['Level 12'] = level12button
                super12button = Button(text='Super 12')
                self_inner.allbuttons['Super 12'] = super12button
                level13button = Button(text='Level 13')
                self_inner.allbuttons['Level 13'] = level13button
                super13button = Button(text='Super 13')
                self_inner.allbuttons['Super 13'] = super13button
                level14button = Button(text='Level 14')
                self_inner.allbuttons['Level 14'] = level14button
                super14button = Button(text='Super 14')
                self_inner.allbuttons['Super 14'] = super14button
                level15button = Button(text='Level 15')
                self_inner.allbuttons['Level 15'] = level15button
                super15button = Button(text='Super 15')
                self_inner.allbuttons['Super 15'] = super15button
                level16button = Button(text='Level 16')
                self_inner.allbuttons['Level 16'] = level16button
                super16button = Button(text='Super 16')
                self_inner.allbuttons['Super 16'] = super16button
                level17button = Button(text='Level 17')
                self_inner.allbuttons['Level 17'] = level17button
                super17button = Button(text='Super 17')
                self_inner.allbuttons['Super 17'] = super17button
                level18button = Button(text='Level 18')
                self_inner.allbuttons['Level 18'] = level18button
                super18button = Button(text='Super 18')
                self_inner.allbuttons['Super 18'] = super18button
                level19button = Button(text='Level 19')
                self_inner.allbuttons['Level 19'] = level19button
                super19button = Button(text='Super 19')
                self_inner.allbuttons['Super 19'] = super19button
                level20button = Button(text='Level 20')
                self_inner.allbuttons['Level 20'] = level20button
                super20button = Button(text='Super 20')
                self_inner.allbuttons['Super 20'] = super20button
                level21button = Button(text='Level 21')
                self_inner.allbuttons['Level 21'] = level21button
                super21button = Button(text='Super 21')
                self_inner.allbuttons['Super 21'] = super21button
                level22button = Button(text='Level 22')
                self_inner.allbuttons['Level 22'] = level22button
                super22button = Button(text='Super 22')
                self_inner.allbuttons['Super 22'] = super22button
                level23button = Button(text='Level 23')
                self_inner.allbuttons['Level 23'] = level23button
                super23button = Button(text='Super 23')
                self_inner.allbuttons['Super 23'] = super23button
                level24button = Button(text='Level 24')
                self_inner.allbuttons['Level 24'] = level24button
                super24button = Button(text='Super 24')
                self_inner.allbuttons['Super 24'] = super24button
                level25button = Button(text='Level 25')
                self_inner.allbuttons['Level 25'] = level25button
                super25button = Button(text='Super 25')
                self_inner.allbuttons['Super 25'] = super25button
                level26button = Button(text='Level 26')
                self_inner.allbuttons['Level 26'] = level26button
                super26button = Button(text='Super 26')
                self_inner.allbuttons['Super 26'] = super26button
                level27button = Button(text='Level 27')
                self_inner.allbuttons['Level 27'] = level27button
                super27button = Button(text='Super 27')
                self_inner.allbuttons['Super 27'] = super27button
                level28button = Button(text='Level 28')
                self_inner.allbuttons['Level 28'] = level28button
                super28button = Button(text='Super 28')
                self_inner.allbuttons['Super 28'] = super28button
                level29button = Button(text='Level 29')
                self_inner.allbuttons['Level 29'] = level29button
                super29button = Button(text='Super 29')
                self_inner.allbuttons['Super 29'] = super29button
                level30button = Button(text='Level 30')
                self_inner.allbuttons['Level 30'] = level30button
                super30button = Button(text='Super 30')
                self_inner.allbuttons['Super 30'] = super30button
                level31button = Button(text='Level 31')
                self_inner.allbuttons['Level 31'] = level31button
                super31button = Button(text='Super 31')
                self_inner.allbuttons['Super 31'] = super31button
                level32button = Button(text='Level 32')
                self_inner.allbuttons['Level 32'] = level32button
                super32button = Button(text='Super 32')
                self_inner.allbuttons['Super 32'] = super32button
                level33button = Button(text='Level 33')
                self_inner.allbuttons['Level 33'] = level33button
                super33button = Button(text='Super 33')
                self_inner.allbuttons['Super 33'] = super33button
                level34button = Button(text='Level 34')
                self_inner.allbuttons['Level 34'] = level34button
                super34button = Button(text='Super 34')
                self_inner.allbuttons['Super 34'] = super34button
                level35button = Button(text='Level 35')
                self_inner.allbuttons['Level 35'] = level35button
                super35button = Button(text='Super 35')
                self_inner.allbuttons['Super 35'] = super35button
                level36button = Button(text='Level 36')
                self_inner.allbuttons['Level 36'] = level36button
                super36button = Button(text='Super 36')
                self_inner.allbuttons['Super 36'] = super36button
                level37button = Button(text='Level 37')
                self_inner.allbuttons['Level 37'] = level37button
                super37button = Button(text='Super 37')
                self_inner.allbuttons['Super 37'] = super37button
                level38button = Button(text='Level 38')
                self_inner.allbuttons['Level 38'] = level38button
                super38button = Button(text='Super 38')
                self_inner.allbuttons['Super 38'] = super38button
                level39button = Button(text='Level 39')
                self_inner.allbuttons['Level 39'] = level39button
                super39button = Button(text='Super 39')
                self_inner.allbuttons['Super 39'] = super39button
                level40button = Button(text='Level 40')
                self_inner.allbuttons['Level 40'] = level40button
                super40button = Button(text='Super 40')
                self_inner.allbuttons['Super 40'] = super40button
                level41button = Button(text='Level 41')
                self_inner.allbuttons['Level 41'] = level41button
                super41button = Button(text='Super 41')
                self_inner.allbuttons['Super 41'] = super41button
                level42button = Button(text='Level 42')
                self_inner.allbuttons['Level 42'] = level42button
                super42button = Button(text='Super 42')
                self_inner.allbuttons['Super 42'] = super42button
                level43button = Button(text='Level 43')
                self_inner.allbuttons['Level 43'] = level43button
                super43button = Button(text='Super 43')
                self_inner.allbuttons['Super 43'] = super43button
                level44button = Button(text='Level 44')
                self_inner.allbuttons['Level 44'] = level44button
                super44button = Button(text='Super 44')
                self_inner.allbuttons['Super 44'] = super44button
                level45button = Button(text='Level 45')
                self_inner.allbuttons['Level 45'] = level45button
                super45button = Button(text='Super 45')
                self_inner.allbuttons['Super 45'] = super45button
                level46button = Button(text='Level 46')
                self_inner.allbuttons['Level 46'] = level46button
                super46button = Button(text='Super 46')
                self_inner.allbuttons['Super 46'] = super46button
                level47button = Button(text='Level 47')
                self_inner.allbuttons['Level 47'] = level47button
                super47button = Button(text='Super 47')
                self_inner.allbuttons['Super 47'] = super47button
                level48button = Button(text='Level 48')
                self_inner.allbuttons['Level 48'] = level48button
                super48button = Button(text='Super 48')
                self_inner.allbuttons['Super 48'] = super48button
                level49button = Button(text='Level 49')
                self_inner.allbuttons['Level 49'] = level49button
                super49button = Button(text='Super 49')
                self_inner.allbuttons['Super 49'] = super49button
                level50button = Button(text='Level 50')
                self_inner.allbuttons['Level 50'] = level50button
                super50button = Button(text='Super 50')
                self_inner.allbuttons['Super 50'] = super50button
                level51button = Button(text='Level 51')
                self_inner.allbuttons['Level 51'] = level51button
                super51button = Button(text='Super 51')
                self_inner.allbuttons['Super 51'] = super51button
                level52button = Button(text='Level 52')
                self_inner.allbuttons['Level 52'] = level52button
                super52button = Button(text='Super 52')
                self_inner.allbuttons['Super 52'] = super52button
                level53button = Button(text='Level 53')
                self_inner.allbuttons['Level 53'] = level53button
                super53button = Button(text='Super 53')
                self_inner.allbuttons['Super 53'] = super53button
                level54button = Button(text='Level 54')
                self_inner.allbuttons['Level 54'] = level54button
                super54button = Button(text='Super 54')
                self_inner.allbuttons['Super 54'] = super54button
                level55button = Button(text='Level 55')
                self_inner.allbuttons['Level 55'] = level55button
                super55button = Button(text='Super 55')
                self_inner.allbuttons['Super 55'] = super55button
                level56button = Button(text='Level 56')
                self_inner.allbuttons['Level 56'] = level56button
                super56button = Button(text='Super 56')
                self_inner.allbuttons['Super 56'] = super56button
                level57button = Button(text='Level 57')
                self_inner.allbuttons['Level 57'] = level57button
                super57button = Button(text='Super 57')
                self_inner.allbuttons['Super 57'] = super57button
                level58button = Button(text='Level 58')
                self_inner.allbuttons['Level 58'] = level58button
                super58button = Button(text='Super 58')
                self_inner.allbuttons['Super 58'] = super58button
                level59button = Button(text='Level 59')
                self_inner.allbuttons['Level 59'] = level59button
                super59button = Button(text='Super 59')
                self_inner.allbuttons['Super 59'] = super59button
                level60button = Button(text='Level 60')
                self_inner.allbuttons['Level 60'] = level60button
                super60button = Button(text='Super 60')
                self_inner.allbuttons['Super 60'] = super60button
                level61button = Button(text='Level 61')
                self_inner.allbuttons['Level 61'] = level61button
                super61button = Button(text='Super 61')
                self_inner.allbuttons['Super 61'] = super61button
                level62button = Button(text='Level 62')
                self_inner.allbuttons['Level 62'] = level62button
                super62button = Button(text='Super 62')
                self_inner.allbuttons['Super 62'] = super62button
                level63button = Button(text='Level 63')
                self_inner.allbuttons['Level 63'] = level63button
                super63button = Button(text='Super 63')
                self_inner.allbuttons['Super 63'] = super63button
                level64button = Button(text='Level 64')
                self_inner.allbuttons['Level 64'] = level64button
                super64button = Button(text='Super 64')
                self_inner.allbuttons['Super 64'] = super64button
                level65button = Button(text='Level 65')
                self_inner.allbuttons['Level 65'] = level65button
                super65button = Button(text='Super 65')
                self_inner.allbuttons['Super 65'] = super65button
                level66button = Button(text='Level 66')
                self_inner.allbuttons['Level 66'] = level66button
                super66button = Button(text='Super 66')
                self_inner.allbuttons['Super 66'] = super66button
                level67button = Button(text='Level 67')
                self_inner.allbuttons['Level 67'] = level67button
                super67button = Button(text='Super 67')
                self_inner.allbuttons['Super 67'] = super67button
                level68button = Button(text='Level 68')
                self_inner.allbuttons['Level 68'] = level68button
                super68button = Button(text='Super 68')
                self_inner.allbuttons['Super 68'] = super68button
                level69button = Button(text='Level 69')
                self_inner.allbuttons['Level 69'] = level69button
                super69button = Button(text='Super 69')
                self_inner.allbuttons['Super 69'] = super69button
                level70button = Button(text='Level 70')
                self_inner.allbuttons['Level 70'] = level70button
                super70button = Button(text='Super 70')
                self_inner.allbuttons['Super 70'] = super70button
                level71button = Button(text='Level 71')
                self_inner.allbuttons['Level 71'] = level71button
                super71button = Button(text='Super 71')
                self_inner.allbuttons['Super 71'] = super71button
                level72button = Button(text='Level 72')
                self_inner.allbuttons['Level 72'] = level72button
                super72button = Button(text='Super 72')
                self_inner.allbuttons['Super 72'] = super72button
                level73button = Button(text='Level 73')
                self_inner.allbuttons['Level 73'] = level73button
                super73button = Button(text='Super 73')
                self_inner.allbuttons['Super 73'] = super73button
                level74button = Button(text='Level 74')
                self_inner.allbuttons['Level 74'] = level74button
                super74button = Button(text='Super 74')
                self_inner.allbuttons['Super 74'] = super74button
                level75button = Button(text='Level 75')
                self_inner.allbuttons['Level 75'] = level75button
                super75button = Button(text='Super 75')
                self_inner.allbuttons['Super 75'] = super75button
                level76button = Button(text='Level 76')
                self_inner.allbuttons['Level 76'] = level76button
                super76button = Button(text='Super 76')
                self_inner.allbuttons['Super 76'] = super76button
                level77button = Button(text='Level 77')
                self_inner.allbuttons['Level 77'] = level77button
                super77button = Button(text='Super 77')
                self_inner.allbuttons['Super 77'] = super77button
                level78button = Button(text='Level 78')
                self_inner.allbuttons['Level 78'] = level78button
                super78button = Button(text='Super 78')
                self_inner.allbuttons['Super 78'] = super78button
                level79button = Button(text='Level 79')
                self_inner.allbuttons['Level 79'] = level79button
                super79button = Button(text='Super 79')
                self_inner.allbuttons['Super 79'] = super79button
                level80button = Button(text='Level 80')
                self_inner.allbuttons['Level 80'] = level80button
                super80button = Button(text='Super 80')
                self_inner.allbuttons['Super 80'] = super80button
                level81button = Button(text='Level 81')
                self_inner.allbuttons['Level 81'] = level81button
                super81button = Button(text='Super 81')
                self_inner.allbuttons['Super 81'] = super81button
                level82button = Button(text='Level 82')
                self_inner.allbuttons['Level 82'] = level82button
                super82button = Button(text='Super 82')
                self_inner.allbuttons['Super 82'] = super82button
                level83button = Button(text='Level 83')
                self_inner.allbuttons['Level 83'] = level83button
                super83button = Button(text='Super 83')
                self_inner.allbuttons['Super 83'] = super83button
                level84button = Button(text='Level 84')
                self_inner.allbuttons['Level 84'] = level84button
                super84button = Button(text='Super 84')
                self_inner.allbuttons['Super 84'] = super84button
                level85button = Button(text='Level 85')
                self_inner.allbuttons['Level 85'] = level85button
                super85button = Button(text='Super 85')
                self_inner.allbuttons['Super 85'] = super85button
                level86button = Button(text='Level 86')
                self_inner.allbuttons['Level 86'] = level86button
                super86button = Button(text='Super 86')
                self_inner.allbuttons['Super 86'] = super86button
                level87button = Button(text='Level 87')
                self_inner.allbuttons['Level 87'] = level87button
                super87button = Button(text='Super 87')
                self_inner.allbuttons['Super 87'] = super87button
                level88button = Button(text='Level 88')
                self_inner.allbuttons['Level 88'] = level88button
                super88button = Button(text='Super 88')
                self_inner.allbuttons['Super 88'] = super88button
                level89button = Button(text='Level 89')
                self_inner.allbuttons['Level 89'] = level89button
                super89button = Button(text='Super 89')
                self_inner.allbuttons['Super 89'] = super89button
                level90button = Button(text='Level 90')
                self_inner.allbuttons['Level 90'] = level90button
                super90button = Button(text='Super 90')
                self_inner.allbuttons['Super 90'] = super90button
                level91button = Button(text='Level 91')
                self_inner.allbuttons['Level 91'] = level91button
                super91button = Button(text='Super 91')
                self_inner.allbuttons['Super 91'] = super91button
                level92button = Button(text='Level 92')
                self_inner.allbuttons['Level 92'] = level92button
                super92button = Button(text='Super 92')
                self_inner.allbuttons['Super 92'] = super92button
                level93button = Button(text='Level 93')
                self_inner.allbuttons['Level 93'] = level93button
                super93button = Button(text='Super 93')
                self_inner.allbuttons['Super 93'] = super93button
                level94button = Button(text='Level 94')
                self_inner.allbuttons['Level 94'] = level94button
                super94button = Button(text='Super 94')
                self_inner.allbuttons['Super 94'] = super94button
                level95button = Button(text='Level 95')
                self_inner.allbuttons['Level 95'] = level95button
                super95button = Button(text='Super 95')
                self_inner.allbuttons['Super 95'] = super95button
                level96button = Button(text='Level 96')
                self_inner.allbuttons['Level 96'] = level96button
                super96button = Button(text='Super 96')
                self_inner.allbuttons['Super 96'] = super96button
                level97button = Button(text='Level 97')
                self_inner.allbuttons['Level 97'] = level97button
                super97button = Button(text='Super 97')
                self_inner.allbuttons['Super 97'] = super97button
                level98button = Button(text='Level 98')
                self_inner.allbuttons['Level 98'] = level98button
                super98button = Button(text='Super 98')
                self_inner.allbuttons['Super 98'] = super98button
                level99button = Button(text='Level 99')
                self_inner.allbuttons['Level 99'] = level99button
                super99button = Button(text='Super 99')
                self_inner.allbuttons['Super 99'] = super99button
                levela0button = Button(text='Level A0')
                self_inner.allbuttons['Level A0'] = levela0button
                supera0button = Button(text='Super A0')
                self_inner.allbuttons['Super A0'] = supera0button
                levela1button = Button(text='Level A1')
                self_inner.allbuttons['Level A1'] = levela1button
                supera1button = Button(text='Super A1')
                self_inner.allbuttons['Super A1'] = supera1button
                levela2button = Button(text='Level A2')
                self_inner.allbuttons['Level A2'] = levela2button
                supera2button = Button(text='Super A2')
                self_inner.allbuttons['Super A2'] = supera2button
                levela3button = Button(text='Level A3')
                self_inner.allbuttons['Level A3'] = levela3button
                supera3button = Button(text='Super A3')
                self_inner.allbuttons['Super A3'] = supera3button
                levela4button = Button(text='Level A4')
                self_inner.allbuttons['Level A4'] = levela4button
                supera4button = Button(text='Super A4')
                self_inner.allbuttons['Super A4'] = supera4button
                levela5button = Button(text='Level A5')
                self_inner.allbuttons['Level A5'] = levela5button
                supera5button = Button(text='Super A5')
                self_inner.allbuttons['Super A5'] = supera5button
                levela6button = Button(text='Level A6')
                self_inner.allbuttons['Level A6'] = levela6button
                supera6button = Button(text='Super A6')
                self_inner.allbuttons['Super A6'] = supera6button
                levela7button = Button(text='Level A7')
                self_inner.allbuttons['Level A7'] = levela7button
                supera7button = Button(text='Super A7')
                self_inner.allbuttons['Super A7'] = supera7button
                levela8button = Button(text='Level A8')
                self_inner.allbuttons['Level A8'] = levela8button
                supera8button = Button(text='Super A8')
                self_inner.allbuttons['Super A8'] = supera8button
                levela9button = Button(text='Level A9')
                self_inner.allbuttons['Level A9'] = levela9button
                supera9button = Button(text='Super A9')
                self_inner.allbuttons['Super A9'] = supera9button
                levelb0button = Button(text='Level B0')
                self_inner.allbuttons['Level B0'] = levelb0button
                superb0button = Button(text='Super B0')
                self_inner.allbuttons['Super B0'] = superb0button
                levelb1button = Button(text='Level B1')
                self_inner.allbuttons['Level B1'] = levelb1button
                superb1button = Button(text='Super B1')
                self_inner.allbuttons['Super B1'] = superb1button
                levelb2button = Button(text='Level B2')
                self_inner.allbuttons['Level B2'] = levelb2button
                superb2button = Button(text='Super B2')
                self_inner.allbuttons['Super B2'] = superb2button

                for button in self_inner.allbuttons:
                    if button[0:5] == "Super":
                        self_inner.supersgui.add_widget(self_inner.allbuttons[button])
                    else:
                        self_inner.levelsgui.add_widget(self_inner.allbuttons[button])
                    self_inner.allbuttons[button].disabled = True

                #dictionary will be { location name : button object }

                # This adds the tab to the bar, can change the name here
                self_inner.add_client_tab("Levels", self_inner.levelsgui)
                self_inner.add_client_tab("Super Levels", self_inner.supersgui)

                return container

        return BubbleBobblePasswordToolManager

    def compile_ids(self):
        self.ids_received = []
        for items in self.items_received:
            self.ids_received.append(int(items[0]))
        if 9 in self.ids_received:
            self.lock_supers = False

    #self.locations_checked will be locations marked complete

    def toolinit(self):
        '''
        disable any buttons for levels that are not available yet
        Maybe change colors for any buttons that are already beaten?
        '''
        pass

    def toolupdate(self):
        '''
        Check what levels should be enabled from new items and enable them
        Change colors for any buttons for levels newly beaten
        Probably need locations_checked or checked_locations don't know which to figure this shit out
        '''
        pass

    def passworddisplay(self, ids: list, level: int, superlevel: bool, separate: bool, multiplication: bool):
    
        #ids is a list of item ids collected
        #level is the in-game level number relevant to the check
        #superlevel is true if the level is a super level and false for a regular level
        #separate is the player's settings about whether supers are relevant
        #multiplication is the player's setting on multiplication mode
        
        '''
        Command that will be called when clicking on a button
        Pop up a MDDialog that shows the password?
        Or find a better option than that
        Takes the EXACT SAME input as levelcheck() except purpose code
        Will call levelcheck() with purpose code 1 once I figure out wtf I'm doing
        '''

    def on_package(self, cmd: str, args: dict) -> None:

        self.compile_ids()

        try:
            if cmd == "Connected":
                slotdata = args['slot_data']
                self.separate_supers = bool(slotdata['separate_super_bubble_bobble_levels'])
                self.lock_supers = bool(slotdata['lock_super_bubble_bobble_levels'])
                self.multiplicationmode = bool(slotdata['multiplicationmode'])
                self.separate = self.lock_supers | self.separate_supers
                #self.toolinit()
        except:
            logger.info('Invalid slot data.  Possible causes would be this is not a Bubble Bobble slot or version mismatch.')
        if cmd != "Connected": self.toolupdate()

# Called from launch(), starts the server_loop (responsible for communicating with the AP server)
# also starts the gui
async def main():
    ctx = BubbleBobblePasswordToolCtx()
    ctx.server_task = asyncio.create_task(server_loop(ctx), name="server loop")
    ctx.run_gui()

    await ctx.ui_task
    await ctx.exit_event.wait()
    await ctx.shutdown()

# The function called to start the client, copy-pasted from CommonClient but without the argument parsing lines
def launch():
    import colorama

    colorama.just_fix_windows_console()

    asyncio.run(main())
    colorama.deinit()
