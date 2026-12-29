from src.basics.mini_app.exceptions import NotFoundError
from src.basics.mini_app.services import get_user


def main():
    for i in range(1, 9):
        try:
            user = get_user(i)
            print(f"查询成功:${user}")
        except NotFoundError as e:
            print(e)


if __name__ == "__main__":
    main()
