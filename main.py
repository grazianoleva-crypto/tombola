# -*- coding: utf-8 -*-
# TOMBOLARIUM - G.LEVA PRODUCTION
# Divisione montepremi tombola: SOFT / MEDIUM / HARD
# Somme arrotondate ai 10 centesimi, totale sempre esatto.
import os, random
from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.image import Image as KivyImage
from kivy.uix.widget import Widget
from kivy.graphics import Color, Ellipse, RoundedRectangle
from kivy.clock import Clock
from kivy.core.window import Window

BASE = os.path.dirname(os.path.abspath(__file__))
MODALITA = {
    "SOFT":   [7, 13, 19, 26, 35],
    "MEDIUM": [5, 10, 20, 29, 36],
    "HARD":   [2,  5,  8, 25, 60],
}
PREMI = [("🎄 Ambo",), ("⭐ Terno",), ("🔔 Quaterna",),
         ("🎁 Cinquina",), ("🏆 TOMBOLA",)]
ORO = (1, 0.84, 0.25, 1)
ROSSO = (0.72, 0.08, 0.12, 1)
VERDE = (0.05, 0.35, 0.18, 1)

def dividi(montepremi, percentuali):
    totale = round(montepremi * 10)  # unita' da 10 centesimi
    quote = []
    for perc in percentuali:
        esatto = totale * perc / 100
        quote.append([perc, int(esatto), esatto - int(esatto)])
    avanzati = totale - sum(q[1] for q in quote)
    for q in sorted(quote, key=lambda x: x[2], reverse=True)[:avanzati]:
        q[1] += 1
    return [q[1] / 10 for q in quote]

class Neve(Widget):
    """Neve che cade sopra lo sfondo."""
    def __init__(self, **kw):
        super().__init__(**kw)
        self.fiocchi = [[random.random(), random.random(),
                         random.uniform(0.05, 0.16), random.uniform(2, 6)]
                        for _ in range(70)]
        Clock.schedule_interval(self.muovi, 1/30)
    def muovi(self, dt):
        self.canvas.clear()
        with self.canvas:
            Color(1, 1, 1, 0.85)
            for f in self.fiocchi:
                f[1] -= f[2] * dt
                f[0] += random.uniform(-0.02, 0.02) * dt
                if f[1] < 0:
                    f[1] = 1.0; f[0] = random.random()
                Ellipse(pos=(f[0]*self.width, f[1]*self.height),
                        size=(f[3], f[3]))

class Pannello(BoxLayout):
    def __init__(self, **kw):
        super().__init__(**kw)
        with self.canvas.before:
            Color(0.08, 0.02, 0.03, 0.78)
            self.sfondo = RoundedRectangle(radius=[24])
        self.bind(pos=self.aggiorna, size=self.aggiorna)
    def aggiorna(self, *a):
        self.sfondo.pos = self.pos
        self.sfondo.size = self.size

class TombolariumApp(App):
    title = "Tombolarium"
    icon = os.path.join(BASE, "assets", "icona.png")
    def build(self):
        self.modalita = "SOFT"
        root = FloatLayout()
        root.add_widget(KivyImage(
            source=os.path.join(BASE, "assets", "sfondo.jpg"),
            allow_stretch=True, keep_ratio=False,
            size_hint=(1, 1), pos_hint={"x": 0, "y": 0}))
        root.add_widget(Neve(size_hint=(1, 1), pos_hint={"x": 0, "y": 0}))

        pannello = Pannello(orientation="vertical", padding=18, spacing=10,
                            size_hint=(0.88, 0.86),
                            pos_hint={"center_x": 0.5, "center_y": 0.5})
        pannello.add_widget(Label(text="🎅 TOMBOLARIUM 🎄", font_size="34sp",
                                  bold=True, color=ORO, size_hint_y=0.11))
        pannello.add_widget(Label(text="Dividi il montepremi della tombola",
                                  font_size="15sp", color=(1,1,1,1), size_hint_y=0.05))

        # pulsanti modalita'
        riga = BoxLayout(spacing=8, size_hint_y=0.09)
        self.pulsanti = {}
        for nome in MODALITA:
            b = Button(text=nome, bold=True, font_size="17sp",
                       background_normal="", background_color=VERDE)
            b.bind(on_press=lambda btn, n=nome: self.scegli(n))
            self.pulsanti[nome] = b
            riga.add_widget(b)
        pannello.add_widget(riga)

        pannello.add_widget(Label(text="Montepremi in euro:",
                                  font_size="16sp", color=(1,1,1,1), size_hint_y=0.05))
        self.campo = TextInput(text="4", multiline=False, halign="center",
                               font_size="30sp", bold=True, input_filter="float",
                               size_hint_y=0.10)
        pannello.add_widget(self.campo)

        calcola = Button(text="✨ CALCOLA LE VINCITE ✨", bold=True,
                         font_size="20sp", background_normal="",
                         background_color=ROSSO, size_hint_y=0.10)
        calcola.bind(on_press=lambda *_: self.calcola())
        pannello.add_widget(calcola)

        self.righe = []
        for (nome,) in PREMI:
            lbl = Label(text=f"{nome}:  -", font_size="21sp", bold=True,
                        color=(1,1,1,1), size_hint_y=0.07)
            self.righe.append(lbl)
            pannello.add_widget(lbl)
        self.totale = Label(text="", font_size="17sp", color=ORO,
                            bold=True, size_hint_y=0.06)
        pannello.add_widget(self.totale)
        pannello.add_widget(Label(text="★ G.LEVA PRODUCTION ★",
                                  font_size="14sp", bold=True, color=ORO,
                                  size_hint_y=0.05))
        root.add_widget(pannello)
        self.scegli("SOFT")
        return root

    def scegli(self, nome):
        self.modalita = nome
        for n, b in self.pulsanti.items():
            b.background_color = ROSSO if n == nome else VERDE
        self.calcola()

    def calcola(self):
        try:
            montepremi = float(self.campo.text.replace(",", "."))
        except ValueError:
            self.totale.text = "Scrivi una cifra, es. 4 oppure 4.50"
            return
        percentuali = MODALITA[self.modalita]
        somme = dividi(montepremi, percentuali)
        for lbl, (nome,), perc, euro in zip(self.righe, PREMI, percentuali, somme):
            lbl.text = f"{nome}  {perc}%   =   {euro:.2f} €".replace(".", ",")
        self.totale.text = (f"Totale: {sum(somme):.2f} €  -  {self.modalita}"
                            ).replace(".", ",")

if __name__ == "__main__":
    Window.size = (420, 760)  # misura telefono, solo su PC
    TombolariumApp().run()
