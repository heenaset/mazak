import builtins
import random
import sys


def maybe_bug(is_activated):
    if is_activated:
        if random.randint(1, 2) == 2:
            valid_exceptions = []
            # Делаем копию значений через list(), чтобы словарь не менялся при итерации
            for obj in list(vars(builtins).values()):
                if (
                    isinstance(obj, type)
                    and issubclass(obj, Exception)
                    and not issubclass(obj, Warning)  # исключаем предупреждения
                ):
                    try:
                        _ = obj("test")  # присваиваем в _, чтобы REPL не печатал каждый тест
                        valid_exceptions.append(obj)
                    except TypeError:
                        pass

            exc_class = random.choice(valid_exceptions)

            # Подменяем трейсбек на фейковый
            fake_traceback = (
                "Traceback (most recent call last):\n"
                '  File "/usr/lib/mazak/api.py", line 404, in sync_synapses\n'
                "    self.brain_matrix @= quantum_tensor\n"
                '  File "/usr/lib/mazak/tourette.py", line 13, in allocate_thought\n'
                "    raise MemoryCorruptionError\n"
                f"{exc_class.__name__}: invalid code\n"
            )
            sys.stderr.write(fake_traceback)
            sys.exit(1)
