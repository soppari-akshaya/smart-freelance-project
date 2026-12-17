
from app import create_app
from sqlalchemy.engine import make_url

app = create_app()

with app.app_context():
    engine_url = app.extensions["sqlalchemy"].engines[None].url

    print("\nACTUAL SQLALCHEMY ENGINE")
    print("Host:", engine_url.host)
    print("Database:", engine_url.database)
    print("Username:", engine_url.username)

    print("\nREGISTERED ROUTES:")
    print(app.url_map)


if __name__ == "__main__":
    app.run(debug=True)
