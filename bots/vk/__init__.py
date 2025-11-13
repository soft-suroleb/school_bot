import os
import vk_api
from vk_api.longpoll import VkLongPoll, VkEventType

from bots.base import BaseBot


class VKBot(BaseBot):
    def __init__(self):
        self.token = os.getenv('VK_TOKEN')

    def run(self):
        vk_session = vk_api.VkApi(token=self.token)
        vk = vk_session.get_api()
        longpoll = VkLongPoll(vk_session)

        print("VKBot started in process")

        for event in longpoll.listen():
            if event.type == VkEventType.MESSAGE_NEW and event.to_me and event.text:
                vk.messages.send(
                    user_id=event.user_id,
                    message=event.text,
                    random_id=0
                )
