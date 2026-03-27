# This files contains your custom actions which can be used to run
# custom Python code.
#
# See this guide on how to implement these action:
# https://rasa.com/docs/rasa/custom-actions


# This is a simple example for a custom action which utters "Hello World!"

# from typing import Any, Text, Dict, List
#
# from rasa_sdk import Action, Tracker
# from rasa_sdk.executor import CollectingDispatcher
#
#
# class ActionHelloWorld(Action):
#
#     def name(self) -> Text:
#         return "action_hello_world"
#
#     def run(self, dispatcher: CollectingDispatcher,
#             tracker: Tracker,
#             domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
#
#         dispatcher.utter_message(text="Hello World!")
#
#         return []
# actions/actions.py
from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

# This is a dummy database. In a real application, you would query
# a real database or call an external API.
DUMMY_ORDER_DATABASE = {
    "123-ABC": {"status": "shipped", "item": "High-Tech Widget"},
    "XYZ-987": {"status": "processing", "item": "Super Gadget"},
    "54321": {"status": "delivered", "item": "Mega Gizmo"}
}

class ActionCheckOrderStatus(Action):

    def name(self) -> Text:
        # This is the name we used in the domain and stories files.
        return "action_check_order_status"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        # 1. Get the order_id from the bot's memory (the slot).
        order_id = tracker.get_slot("order_id")

        if not order_id:
            dispatcher.utter_message(text="It looks like you didn't provide an order ID.")
            return []

        # 2. Look up the order in our dummy database.
        order_data = DUMMY_ORDER_DATABASE.get(order_id)

        # 3. Respond to the user.
        if order_data:
            response_text = f"Your order for a '{order_data['item']}' has a status of: {order_data['status']}."
        else:
            response_text = f"I'm sorry, I could not find an order with the ID '{order_id}'. Please check the ID and try again."

        dispatcher.utter_message(text=response_text)

        return []