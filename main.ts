input.onPinPressed(TouchPin.P0, function () {
    proyectorEncendido = !(proyectorEncendido)
    if (proyectorEncendido) {
        basic.showString("Proyector ON")
        basic.showIcon(IconNames.Heart)
        basic.showIcon(IconNames.Square)
        basic.showIcon(IconNames.SmallSquare)
        basic.showIcon(IconNames.Heart)
    } else {
        basic.showString("Proyector OFF")
    }
})
input.onLogoEvent(TouchButtonEvent.Pressed, function () {
    let asistencia: number[] = []
    asistencia.push(control.millis())
    basic.showString("Asistencia OK")
})
input.onButtonPressed(Button.A, function () {
    basic.showString("Biblioteca Offline")
})
input.onButtonPressed(Button.B, function () {
    basic.showString("Videos y Juegos")
})
let luz = 0
let temp = 0
let ruido = 0
let proyectorEncendido = false
let bajoConsumo = false
basic.forever(function () {
    if (input.acceleration(Dimension.X) > 1000) {
        basic.showString("Obstaculo!")
    }
})
basic.forever(function () {
    ruido = input.soundLevel()
    temp = input.temperature()
    luz = input.lightLevel()
    if (ruido > 150 || temp > 35 || luz < 20) {
        basic.showString("Ambiente NO adecuado")
    }
})
