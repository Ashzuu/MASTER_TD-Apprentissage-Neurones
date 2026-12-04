from fann2 import libfann

def xor_network():
    connection_rate = 1
    learning_rate = 0.7

    input = 2
    hidden = 4
    output = 1

    error = 0.0001
    iterations = 100000
    reports = 10

    network = libfann.neural_net()
    network.create_sparse_array(connection_rate, (input, hidden, output))
    network.set_learning_rate(learning_rate)
    network.set_activation_function_output(libfann.SIGMOID_SYMMETRIC_STEPWISE)

    network.train_on_file('data/xor.data', iterations, reports, error)
    network.save('data/xor.net')

def lang_network():
    connection_rate = 1
    learning_rate = 0.7

    input = 6
    hidden = 5
    output = 3

    error = 0.0001
    iterations = 100000
    reports = 10

    lang_nn = libfann.neural_net()
    lang_nn.create_sparse_array(connection_rate, (input, hidden, output))
    lang_nn.set_learning_rate(learning_rate)
    lang_nn.set_activation_function_output(libfann.SIGMOID)

    lang_nn.train_on_file('data/lang.data', iterations, reports, error)
    lang_nn.save('data/lang.net')

def test_lang_network():
    lang_nn = libfann.neural_net()
    lang_nn.create_from_file('data/lang.net')

    datasets = [
        [0.017857142857142856, 0.017857142857142856, 0.0, 0.0, 0.041666666666666664, 0.0],
        [0.022727272727272728, 0.0, 0.0, 0.0, 0.08333333333333333, 0.0],
        [0.0, 0.050724637681159424, 0.007246376811594203, 0.0, 0.028985507246376812, 0.007246376811594203]
    ]

    for dataset in datasets:
        resultat = lang_nn.run(dataset)
        index_max, value_max = max(enumerate(resultat), key=lambda x: x[1])
        print('fr' if index_max == 0 else 'en' if index_max == 1 else 'it')


test_lang_network()