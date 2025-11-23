# Разработай систему управления учетными записями пользователей для небольшой компании. Компания разделяет сотрудников
# на обычных работников и администраторов. У каждого сотрудника есть уникальный идентификатор (ID), имя и уровень доступа.
# Администраторы, помимо обычных данных пользователей, имеют дополнительный уровень доступа
# и могут добавлять или удалять пользователя из системы.
#
# Требования:
#
# 1.Класс `User*: Этот класс должен инкапсулировать данные о пользователе:
# ID, имя и уровень доступа ('user' для обычных сотрудников).
#
# 2.Класс `Admin`: Этот класс должен наследоваться от класса `User`.
# Добавь дополнительный атрибут уровня доступа, специфичный для администраторов ('admin').
#   Класс должен также содержать методы `add_user` и `remove_user`,
#   которые позволяют добавлять и удалять пользователей из списка (представь, что это просто список экземпляров `User`).
#
# 3.Инкапсуляция данных: Убедись, что атрибуты классов защищены от прямого доступа и модификации снаружи.
# Предоставь доступ к необходимым атрибутам через методы (например, get и set методы).
from enum import unique


class User:
    def __init__(self, id_user, name):
        self.__id = id_user
        self.__name = name
        self.__level_access = 'user'

    def get_id(self):
        return self.__id
    def get_name(self):
        return self.__name
    def get_level_access(self):
        return self.__level_access


class Admin(User):
    def __init__(self, id_admin, name):
        super().__init__(id_admin, name)
        self.__level_access = 'admin'

    def add_user(self, users_list, new_user):
        unique_id = [user.get_id() for user in users_list]
        if new_user.get_id() in unique_id:
            print(f"Ошибка: Пользователь с идентификатором '{new_user.get_id()}' уже существует.")
        elif isinstance(new_user, User):
            users_list.append(new_user)
            print(f"Пользователь {new_user.get_name()} успешно добавлен.")
        else:
            print("Ошибка: Объект не является экземпляром класса User")

    def remove_user(self, users_list, user_name):
        for user in users_list:
            if user.get_id() == user_name.get_id():
                users_list.remove(user)
                print(f"Пользователь {user.get_name()} удален из системы.")
                break
        else:
            print("Пользователь не найден!")

    # Метод вывода информации о пользователях
    def get_info_users(self, users_list):
        """Метод выводит информацию обо всех пользователях."""
        for user in users_list:
            print(f"{user.get_id()} - {user.get_name()} ({user.get_level_access()})")

if __name__ == "__main__":
    user1 = User("U001", "Сергей Петров")
    print(user1.get_id())
    user2 = User("U002", "Семен Петров")
    user3 = User("U003", "Сергей Сотников")

    admin1 = Admin("A001", "Алексей Дворецкий")
    admin2 = Admin("A002", "Алексей Семенов")
    admin3 = Admin("A003", "Дмитрий Червонов")

    all_users = [user1, user2, user3]
    admin1.get_info_users(all_users)
    admin1.add_user(all_users, user1)
    admin1.add_user(all_users, user2)
    admin2.add_user(all_users, user3)
    print("Данные системы успешно обновлены!")

    admin3.remove_user(all_users, user2)
    admin2.get_info_users(all_users)
    print("Данные системы успешно обновлены!")



