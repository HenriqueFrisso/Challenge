from libs.motores import Motores
import time
import libs.sensorCorReflexao as sensorCorReflexao
import Valores
#import Movimentos


motores = Motores(True)

sensor = sensorCorReflexao.CorReflexao(5)



# Parâmetros PID
Kp = Valores.Kp
# Ki = 0
Kd = Valores.Kd


# Estado do PID
integral = 0
last_error = 0

# Posições relativas dos sensores
sensor_positions = [3, 1, -1, -3]


def set_motor_speeds(left_speed, right_speed):
    """
    Define a velocidade dos motores.
    Substitua isso com o controle real dos motores.
    """
    print(f"Motor Esq: {left_speed:.2f}, Motor Dir: {right_speed:.2f}")

def calculate_error(reflections):
    """
    Calcula a posição da linha com base nos sensores.
    """
    total_weight = 0
    total_value = 0

    esquerdo = reflections[0]
    direito = reflections[3]

    erro = esquerdo - direito



    # for i in range(4):
    #     # Inverter valor: 0 (preto) vira 100, 100 (branco) vira 0
    #     # weight = 100 - reflections[i]
    #     weight = reflections[i]
    #     total_weight += weight
    #     total_value += weight * sensor_positions[i]

    # if total_weight == 0:
    #     return 0  # Linha perdida?
    
    # position = total_value / total_weight
    return erro

def seguirLinha(vel):
    motores.direcao_motor(2, motores.NORMAL)
    motores.direcao_motor(1, motores.INVERTIDO)
    global integral, last_error

    reflections = sensor.le_reflexao()
    error = calculate_error(reflections)
    # print(error)

    # PID
    integral += error
    derivative = error - last_error
    output = Kp * error + Kd * derivative

    # Ajuste das velocidades
    left_speed = vel - output
    right_speed = vel + output

    motores.velocidade_motores(left_speed, right_speed)

    last_error = error
