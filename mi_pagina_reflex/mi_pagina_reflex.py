import reflex as rx


class State(rx.State):
    mensaje: str = "¡Haz clic en el botón para recibir un saludo!"
    contador: int = 0

    mensajes = [
        "¡Hola, mundo! 🌍",
        "¡Bienvenido a Reflex! 🚀",
        "¡Python en el frontend! 🐍",
        "¡Esto es increíble! ✨",
        "¡Sigue explorando! 🎉",
    ]

    def cambiar_mensaje(self):
        self.contador += 1
        index = (self.contador - 1) % len(self.mensajes)
        self.mensaje = self.mensajes[index]


def index() -> rx.Component:
    return rx.center(
        rx.vstack(
            rx.heading("¡Mi Primera Página Web!", size="9"),
            rx.text(
                "Bienvenido a mi primera app construida con Python y Reflex.",
                size="4",
            ),
            rx.text(State.mensaje, size="5", color="violet"),
            rx.text(f"Clics: {State.contador}", color="gray"),
            rx.button(
                "⚡ Cambiar Mensaje",
                on_click=State.cambiar_mensaje,
                color_scheme="violet",
                size="3",
            ),
            align="center",
            spacing="5",
        ),
        height="100vh",
    )


app = rx.App()
app.add_page(index)