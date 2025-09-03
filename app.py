from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy


# Создаем приложение Flask
app = Flask(__name__)

# Настраиваем подключение к базе данных
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///H:\\2024-2025\\МДК.01.01 ИСП.22А\\API Python\\students.db'
db = SQLAlchemy(app)


# Определяем модель таблицы
class Person(db.Model):
    __tablename__ = "Person"
    ID = db.Column(db.Integer, primary_key=True)
    lastname = db.Column(db.String(80), nullable=False)
    firstname = db.Column(db.String(120), unique=True, nullable=False)
    scholarship = db.Column(db.Integer)

    def __repr__(self):
        return f'<Person {self.lastname}>'


# Создаем таблицу (если она еще не существует)
# with app.app_context():
  # db.create_all()


# Маршрут для получения всех студентов
@app.route('/persons', methods=['GET'])
def get_persons():
    persons = Person.query.all()
    result = []
    for person in persons:
        person_data = {
            'ID': person.ID,
            'lastname': person.lastname,
            'firstname': person.firstname,
            'scholarship': person.scholarship
        }
        result.append(person_data)
    print(result)
    return jsonify(result)


# Маршрут для получения конкретного студента по ID
@app.route('/persons/<int:person_id>', methods=['GET'])
def get_person_by_id(person_id):
    person = Person.query.get_or_404(person_id)

    person_data = {
        'id': person.ID,
        'lastname': person.lastname,
        'firstname': person.firstname,
        'scholarship': person.scholarship
    }

    return jsonify(person_data)


# Маршрут для добавления нового пользователя
@app.route('/persons', methods=['POST'])
def create_person():
    data = request.get_json()
    new_person = Person(
        lastname=data['lastname'],
        firstname=data['firstname'])
    db.session.add(new_person)
    db.session.commit()
    return jsonify({'message': 'Новый студент успешно создан!'})

# Маршрут для обновления студента
@app.route('/person/<int:person_id>', methods=['PUT'])
def update_person(person_id):
    data = request.get_json()
    person = Person.query.get_or_404(person_id)
    if 'lastname' in data:
        person.lastname = data['lastname']
    if 'firstname' in data:
        person.firstname = data['firstname']
    if 'scholarship' in data:
        person.scholarship = data['scholarship']
    db.session.commit()
    return jsonify({'message': 'Студент успешно обновлен!'})


# Маршрут для удаления студента
@app.route('/person/<int:person_id>', methods=['DELETE'])
def delete_person(person_id):
    person = Person.query.get_or_404(person_id)
    db.session.delete(person)
    db.session.commit()
    return jsonify({'message': 'Студент успешно удален!'})


# Запускаем сервер
if __name__ == '__main__':
    app.run(debug=True)