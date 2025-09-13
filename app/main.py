from litestar import Litestar

from app.db.connect import sqlalchemy_plugin


def main():
    app = Litestar(
        plugins=[sqlalchemy_plugin]
    )


if __name__ == "__main__":
    main()
