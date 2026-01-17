from datetime import datetime
import os, json

class Log():
    count_success = 0
    count_error = 0

    time_format = '%Y-%m-%d'

    message_color = '\x1b[1m'
    success_color = '\x1b[1;32m' # Green
    error_color = '\x1b[1;31m' # Red
    reset_color = '\x1b[0m'

    message_symbol = None
    success_symbol = '[OK]'
    error_symbol = '[!!]'

    message_model = '{color}{symbol} - {message}{reset_color}'

    dir_path = 'log'
    
    def __init__(self):
        raise SyntaxError("Esta classe é estática e não pode ser instanciada.")
    
    @classmethod
    def save(cls, data):
        os.makedirs(cls.dir_path, exist_ok=True)

        now = datetime.now()
        data['time'] = now.strftime('%Y-%m-%d %H:%M:%S')
        file_path = f'{cls.dir_path}/log_{now.strftime(cls.time_format)}.json'
        content = []
        
        if os.path.exists(file_path):
            with open(file_path, 'r', encoding='utf-8') as file:
                try:
                    content = json.load(file)
                    if not isinstance(content, list):
                        content = [content]
                except json.JSONDecodeError:
                    content = []

        content.append(data)

        with open(file_path, 'w', encoding='utf-8') as file:
            json.dump(content, file, indent=4, ensure_ascii=False)
    
    @classmethod
    def message(cls, message: str):
        message = message.lower()
        
        common_message = cls.message_model.format(
            color = cls.message_color,
            symbol = cls.message_symbol,
            message = message,
            reset_color = cls.reset_color
        )

        if not cls.message_symbol:
            common_message = common_message.replace('None - ', '')

        print(common_message)

        data = {
            'status': 'message',
            'message': message
        }

        cls.save(data)

    @classmethod
    def success(cls, message: str):
        message = message.lower()

        cls.count_success += 1

        success_message = cls.message_model.format(
            color = cls.success_color,
            symbol = cls.success_symbol,
            message = message,
            reset_color = cls.reset_color
        )

        print(success_message)

        data = {
            'status': 'success',
            'message': message
        }

        cls.save(data)
    
    @classmethod
    def error(cls, message: str):
        message = message.lower()
        
        cls.count_error += 1

        error_message = cls.message_model.format(
            color = cls.error_color,
            symbol = cls.error_symbol,
            message = message,
            reset_color = cls.reset_color
        )

        print(error_message)

        data = {
            'status': 'error',
            'message': message
        }

        cls.save(data)
    
    @classmethod
    def exception(cls, exception: Exception, message: str | None = None):
        cls.count_error += 1

        exception_str = f'{type(exception).__name__}: {str(exception)}'

        error_message = cls.message_model.format(
            color = cls.error_color,
            symbol = cls.error_symbol,
            message = f'{message.lower()} - {exception_str}' if message else exception_str,
            reset_color = cls.reset_color
        )

        print(error_message)

        data = {
            'status': 'exception',
            'message': message,
            'exception_type': type(exception).__name__,
            'exception': str(exception)
        }

        cls.save(data)

# TODO: summary.
# TODO: warning.

if __name__ == '__main__':
    Log.success('Mensagem de teste...')
    Log.error('teste de erro!')
    Log.message('Mensagem de teste 2')
    Log.message('Mensagem de teste 3')
    try:
        5 / 0
    except Exception as e:
        Log.exception(e, 'Teste de erro 2')
        Log.exception(e)
