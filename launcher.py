import os
from pathlib import Path
import socket
import sys
import threading
import time
import webbrowser


def main():
    resource_dir = Path(getattr(sys, '_MEIPASS', Path(__file__).resolve().parent))
    data_dir = Path(os.environ.get('LOCALAPPDATA', Path.home() / 'AppData' / 'Local')) / 'UNOGame'
    data_dir.mkdir(parents=True, exist_ok=True)

    os.environ['UNO_RESOURCE_DIR'] = str(resource_dir)
    os.environ['UNO_DATA_DIR'] = str(data_dir)
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

    import django
    from django.core.management import call_command

    django.setup()
    call_command('migrate', interactive=False, verbosity=0)

    with socket.socket() as port_socket:
        port_socket.bind(('127.0.0.1', 0))
        port = port_socket.getsockname()[1]

    url = f'http://127.0.0.1:{port}/'
    server = threading.Thread(
        target=call_command,
        args=('runserver', f'127.0.0.1:{port}'),
        kwargs={'use_reloader': False, 'verbosity': 1},
        daemon=True,
    )
    server.start()

    for _ in range(300):
        if not server.is_alive():
            raise RuntimeError('Server UNO berhenti sebelum siap.')
        try:
            with socket.create_connection(('127.0.0.1', port), timeout=0.2):
                break
        except OSError:
            time.sleep(0.1)
    else:
        raise RuntimeError('Server UNO tidak merespons setelah 30 detik.')

    print(f'UNO siap dimainkan: {url}', flush=True)
    print('Tutup jendela ini untuk menghentikan game.')
    if os.environ.get('UNO_NO_BROWSER') != '1':
        webbrowser.open(url)
    server.join()


if __name__ == '__main__':
    main()
