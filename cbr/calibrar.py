from libs.motores import Motores


import libs.sensorCorReflexao as sensorCorReflexao
sensor = sensorCorReflexao.CorReflexao(5)

while True:
    print(sensor.le_hsv(1))
    print(sensor.le_hsv(2))
    print(sensor.le_hsv(3))
motores = Motores(True)