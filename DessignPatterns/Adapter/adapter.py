from abc import ABC, abstractmethod


class XboxController(ABC):
    @abstractmethod
    def press_a(self) -> None:
        pass

    @abstractmethod
    def press_b(self) -> None:
        pass


class PlayStationController:
    def press_cross(self) -> None:
        print("[PS Controller] Cross (X) button pressed -> Jump!")

    def press_circle(self) -> None:
        print("[PS Controller] Circle (O) button pressed -> Dodge!")


class PSControllerAdapter(XboxController):
    def __init__(self, ps_controller: PlayStationController):
        self.ps_controller = ps_controller

    def press_a(self) -> None:
        self.ps_controller.press_cross()

    def press_b(self) -> None:
        self.ps_controller.press_circle()


def play_game(controller: XboxController) -> None:
    controller.press_a()
    controller.press_b()


if __name__ == "__main__":
    ps5_pad = PlayStationController()
    adapted_controller = PSControllerAdapter(ps5_pad)

    play_game(adapted_controller)
