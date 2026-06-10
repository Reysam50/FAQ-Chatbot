import customtkinter as ctk

from chatbot.chatbot import FAQChatbot


class ChatUI(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title("University FAQ Chatbot")
        self.geometry("900x600")
        self.minsize(700, 500)

        try:
            self.iconbitmap("assets/chatbot.ico")
        except:
            pass

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.bot = FAQChatbot("data/faq.json")

        self.title_label = ctk.CTkLabel(
            self,
            text="University FAQ Chatbot",
            font=("Arial", 24, "bold")
        )

        self.title_label.pack(
            pady=(10, 5)
        )

        self.create_widgets()

    def create_widgets(self):

        # Scrollable chat area
        self.chat_container = ctk.CTkScrollableFrame(self)

        self.chat_container.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        self.input_frame = ctk.CTkFrame(self)

        self.input_frame.pack(
            fill="x",
            padx=10,
            pady=10
        )

        self.user_entry = ctk.CTkEntry(
            self.input_frame,
            placeholder_text="Type your question..."
        )

        self.user_entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=5,
            pady=5
        )

        self.user_entry.bind(
            "<Return>",
            lambda event: self.send_message()
        )

        self.send_button = ctk.CTkButton(
            self.input_frame,
            text="Send",
            command=self.send_message
        )

        self.send_button.pack(
            side="right",
            padx=5,
            pady=5
        )

        self.add_bubble(
            "Hello! Ask me a question.",
            "bot"
        )

    def add_bubble(self, message, sender):

        # Row container
        row_frame = ctk.CTkFrame(
            self.chat_container,
            fg_color="transparent"
        )

        row_frame.pack(
            fill="x",
            padx=10,
            pady=5
        )

        if sender == "user":

            bubble_color = "#1F6AA5"

            bubble = ctk.CTkFrame(
                row_frame,
                fg_color=bubble_color,
                corner_radius=18
            )

            bubble.pack(
                anchor="e",
                padx=(150, 0)
            )

            sender_name = "You"

        else:

            bubble_color = "#784E00"

            bubble = ctk.CTkFrame(
                row_frame,
                fg_color=bubble_color,
                corner_radius=18
            )

            bubble.pack(
                anchor="w",
                padx=(0, 150)
            )

            sender_name = "UniBot"

        sender_label = ctk.CTkLabel(
            bubble,
            text=sender_name,
            font=("Arial", 11, "bold")
        )

        sender_label.pack(
            anchor="w",
            padx=12,
            pady=(8, 0)
        )

        message_label = ctk.CTkLabel(
            bubble,
            text=message,
            justify="left",
            wraplength=450
        )

        message_label.pack(
            anchor="w",
            padx=12,
            pady=(2, 10)
        )

        self.after(
            50,
            lambda: self.chat_container._parent_canvas.yview_moveto(1.0)
        )

    def send_message(self):

        user_question = self.user_entry.get().strip()

        if not user_question:
            return

        self.add_bubble(
            user_question,
            "user"
        )

        answer, score = self.bot.get_response(
            user_question
        )

        self.add_bubble(
            answer,
            "bot"
        )

        self.user_entry.delete(
            0,
            "end"
        )