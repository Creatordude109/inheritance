class vehicle:
    def __init__(self,name,max_speed,mileage):
        self.name = name
        self.max_speed=max_speed
        self.mileage=mileage


class bus(vehicle):
    pass

school_bus =bus("School volvo",180,12)
print("Vehicle Name:",school_bus.name)
print("max_speed:",school_bus.max_speed)
print("mileage:",school_bus.mileage)