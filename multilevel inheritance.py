class devices:
    details="all electric devices"
    def __init__(self):
        print(self)


class headphone(devices):
    details= "it is smartphone"
    @staticmethod
    def __init__(device_name):
        print(device_name)

class sumsumg(headphone):
    details ="samsung galaxy g5"
    @staticmethod
    def __init__(mobile_name):
        print(mobile_name)

print(devices.details)
print(headphone.details)
print(sumsumg.details)
