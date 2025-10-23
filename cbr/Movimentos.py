from enum import IntEnum 
from libs.motores import Motores
import time
import Valores

class Motor(IntEnum):
    DIREITO = 1
    ESQUERDO = 2

class Servo(IntEnum):
    GARRA = 1
    HORIZONTAL = 3
    VERTICAL = 4

class ServoGarra(IntEnum):
    FECHADO = 0
    ABERTO = 180

class ServoVertical(IntEnum):
    LEVANTADO = 30
    ENTREGA_1 = 120
    ENTREGA_2 = 140
    PEGAR_1 = 140
    PEGAR_2 = 180

class ServoHorizontal(IntEnum):
    ABERTO = 80
    FECHADO = 180


motores = Motores(True)


def inicia():
    motores.move_servo(Servo.GARRA,ServoGarra.ABERTO)
    motores.move_servo(Servo.HORIZONTAL,ServoHorizontal.FECHADO)
    motores.move_servo(Servo.VERTICAL,ServoVertical.LEVANTADO)


def pega():
    motores.move_servo(Servo.GARRA,ServoGarra.ABERTO)
    time.sleep(0.3)
    motores.move_servo(Servo.VERTICAL,ServoVertical.PEGAR_1)
    time.sleep(0.3)
    for i in range(3):
        andar()
    time.sleep(0.3)
    motores.move_servo(Servo.VERTICAL,ServoVertical.PEGAR_2)
    time.sleep(0.2)
    for i in range(3):
        andar(-1)
    motores.move_servo(Servo.GARRA,ServoGarra.FECHADO)
    time.sleep(0.2)
    motores.move_servo(Servo.VERTICAL,ServoVertical.LEVANTADO)


def deixar(i):
    motores.move_servo(Servo.GARRA,ServoGarra.FECHADO)
    motores.move_servo(Servo.HORIZONTAL,ServoHorizontal.ABERTO)
    motores.move_servo(Servo.GARRA,ServoGarra.FECHADO)
    time.sleep(0.4)
    motores.move_servo(Servo.GARRA,ServoGarra.FECHADO)
    motores.move_servo(Servo.VERTICAL,ServoVertical.ENTREGA_1)
    for i in range(3*i):
        motores.move_servo(1,0)
        andar()
    motores.move_servo(Servo.VERTICAL,ServoVertical.ENTREGA_2)
    time.sleep(0.6)
    motores.move_servo(Servo.GARRA,ServoGarra.ABERTO)
    time.sleep(0.7)
    motores.move_servo(Servo.VERTICAL,ServoVertical.LEVANTADO)

def prepara():
    motores.move_servo(3,80)
    time.sleep(0.4)
    motores.move_servo(4,120)
    time.sleep(0.2)
    for i in range(3):
        andar()

def virarDireita():
    motores.direcao_motor(Motor.ESQUERDO, motores.NORMAL)
    motores.direcao_motor(Motor.DIREITO, motores.NORMAL)
    motores.move_motor(Motor.ESQUERDO, 50,640)
    motores.move_motor(Motor.DIREITO, 50,640)
    
    while (motores.estado_motor(Motor.ESQUERDO) != 0 and motores.estado_motor(Motor.DIREITO) != 0):
        motores.estado()



def virarEsquerda():
    motores.direcao_motor(Motor.ESQUERDO, motores.INVERTIDO)
    motores.direcao_motor(Motor.DIREITO, motores.INVERTIDO)
    motores.move_motor(Motor.ESQUERDO, 50,640)
    motores.move_motor(Motor.DIREITO, 50,640)

    while (motores.estado_motor(Motor.ESQUERDO) != 0 and motores.estado_motor(Motor.DIREITO) != 0):
        motores.estado()

def andar(dir=1):
    motores.direcao_motor(Motor.ESQUERDO, motores.NORMAL)
    motores.direcao_motor(Motor.DIREITO, motores.INVERTIDO)
    motores.move_motor(Motor.ESQUERDO, dir*Valores.VelMotorEsquerdo,30)
    motores.move_motor(Motor.DIREITO, dir*Valores.VelMotorDireito,30)
    
    while (motores.estado_motor(Motor.ESQUERDO) != 0 and motores.estado_motor(Motor.DIREITO) != 0):
        motores.estado()
