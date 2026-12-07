
class Truck:
    speed = 80
    def deliver(self, cargo: str) -> str:
        return f'Жүк көлігі <{cargo}> жүгін жолмен тасиды'

class Ship:
    speed = 30
    def deliver(self, cargo: str) -> str:
        return f'Кеме <{cargo}> жүгін теңізбен тасиды'

class Plane:
    speed = 800
    def deliver(self, cargo: str) -> str:
        return f'Ұшақ <{cargo}> жүгін әуемен тасиды'

class Logistics:
    def create_transport(self):
        raise NotImplementedError

    def plan_delivery(self, cargo: str, distance_km: int) -> str:
        transport = self.create_transport()
        hours = distance_km / transport.speed
        return f'{transport.deliver(cargo)}, жолда {hours:.1f} сағ'


class RoadLogistics(Logistics):
    def create_transport(self):
        return Truck()


class SeaLogistics(Logistics):
    def create_transport(self):
        return Ship()


class AirLogistics(Logistics):
    def create_transport(self):
        return Plane()


def get_logistics(kind):
    if kind == 'road':
        return RoadLogistics()
    elif kind == 'sea':
        return SeaLogistics()
    elif kind == 'air':
        return AirLogistics()
    else:
        raise ValueError(f'Белгісіз логистика түрі: {kind}')


if __name__ == '__main__':
    for kind in ('road', 'sea', 'air'):
        print(get_logistics(kind).plan_delivery('Жиһаз', 2400))

try:
    get_logistics('train')
except ValueError as e:
    print('Қате:', e)
