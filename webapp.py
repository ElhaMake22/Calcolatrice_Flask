from flask import Flask, render_template, request

app = Flask(__name__)

# @app.route('/')
# def index():
#     return render_template('index.html')

# @app.route('/hello/<name>')
# def hello(name):
#     return render_template('page.html', name=name)

@app.route('/', methods=['GET', 'POST'])
def calculator(): # funzione per fare la calcolatrice collegata all'html
    result = None
    if request.method == 'POST': # mando i dati
        try:
            num1 = float(request.form.get('num1'))
            num2 = float(request.form.get('num2'))
            operation = request.form.get('operation')

            if operation == 'add':
                result = num1 + num2
            elif operation == 'subtract':
                result = num1 - num2
            elif operation == 'multiply':
                result = num1 * num2
            elif operation == 'divide':
                if num2 != 0: # controllo divisone 0
                    result = round(num1 / num2, 2)
                else:
                    result = "Errore: Divisione per zero!"
            
            
        except ValueError:
            result = "Errore: Inserisci numeri validi."
        except TypeError:
            result = "Errore: Seleziona un'operazione."
        except Exception as e:
            result = f"Errore generico: {e}"

    return render_template('calculator.html', result=result)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
