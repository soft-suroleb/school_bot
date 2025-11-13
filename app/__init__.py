from multiprocessing import Process

from bots.interface import IBot

class App:
    def __init__(self, bots: list[type[IBot]]):
        self.bots = bots

    def run(self):
        processes = [
            Process(target=bot().run, daemon=True)
            for bot in self.bots
        ]

        for process in processes:
            process.start()

        for process in processes:
            process.join()
