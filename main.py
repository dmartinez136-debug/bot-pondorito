def on_pin_pressed_p0():
    global proyectorEncendido
    proyectorEncendido = not (proyectorEncendido)
    if proyectorEncendido:
        basic.show_string("Proyector ON")
        basic.show_icon(IconNames.HEART)
        basic.show_icon(IconNames.SQUARE)
        basic.show_icon(IconNames.SMALL_SQUARE)
        basic.show_icon(IconNames.HEART)
    else:
        basic.show_string("Proyector OFF")
input.on_pin_pressed(TouchPin.P0, on_pin_pressed_p0)

def on_logo_pressed():
    asistencia: List[number] = []
    asistencia.append(control.millis())
    basic.show_string("Asistencia OK")
input.on_logo_event(TouchButtonEvent.PRESSED, on_logo_pressed)

def on_button_pressed_a():
    basic.show_string("Biblioteca Offline")
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    basic.show_string("Videos y Juegos")
input.on_button_pressed(Button.B, on_button_pressed_b)

luz = 0
temp = 0
ruido = 0
proyectorEncendido = False
bajoConsumo = False

def on_forever():
    if input.acceleration(Dimension.X) > 1000:
        basic.show_string("Obstaculo!")
basic.forever(on_forever)

def on_forever2():
    global ruido, temp, luz
    ruido = input.sound_level()
    temp = input.temperature()
    luz = input.light_level()
    if ruido > 150 or temp > 35 or luz < 20:
        basic.show_string("Ambiente NO adecuado")
basic.forever(on_forever2)
