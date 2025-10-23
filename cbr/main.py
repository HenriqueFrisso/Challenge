from libs.motores import Motores
import libs.sensorCorReflexao as sensorCorReflexao
import time
import Valores
import Movimentos as mover
from PID import seguirLinha



sensor = sensorCorReflexao.CorReflexao(5)


while True:
    seguirLinha(Valores.base_speed)
    mover.inicia()
    print("A")
    if(sensor.le_hsv(1)[0] > 60 and sensor.le_hsv(1)[0] < 85
        and sensor.le_hsv(2)[0] > 60 and sensor.le_hsv(2)[0] < 85
        and sensor.le_hsv(3)[0] > 60 and sensor.le_hsv(3)[0] < 85):
        print("C")
        mover.virarDireita()
        mover.virarDireita()
        for i in range(6):
            seguirLinha(50)
    # if((sensor.le_reflexao()[0] < 18 and sensor.le_reflexao()[1] < 18 and sensor.le_reflexao()[2] < 18)
    #     or (sensor.le_reflexao()[1] < 18 and sensor.le_reflexao()[2] < 18 and sensor.le_reflexao()[3] < 18)):
    #     cont+=multi
    #     motores.para_motores()
    #     time.sleep(1)



    
    
    # time.sleep(0.05)  # 20 Hz
