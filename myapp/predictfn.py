# import os
#
# import cv2
# # from keras.engine.saving import load_model
# from keras.models import load_model
#
# # manipulate with numpy,load with panda
# import numpy as np
#
# def predict(fn):
#     dataset=read_dataset1(fn)
#     (mnist_row, mnist_col, mnist_color) = 48, 48, 1
#
#     dataset = dataset.reshape(dataset.shape[0], mnist_row, mnist_col, mnist_color)
#     dataset=dataset/255
#     mo = load_model(r"C:\Users\moham\OneDrive\Desktop\quicksort Blossom\myapp\model1.h5")
#
#     # predict probabilities for test set
#
#     yhat_classes = mo.predict_classes(dataset, verbose=0)
#     return yhat_classes
#
# def read_dataset1(path):
#     data_list = []
#     label_list = []
#
#     file_path = os.path.join(path)
#     img = cv2.imread(file_path, cv2.IMREAD_GRAYSCALE)
#     res = cv2.resize(img, (48, 48), interpolation=cv2.INTER_CUBIC)
#     data_list.append(res)
#     # label = dirPath.split('/')[-1]
#
#     # label_list.remove("./training")
#     return (np.asarray(data_list, dtype=np.float32))
# #
# #     print(yhat_classes)
#
# # res=predict(r"E:\IV MEPPADI\sampledeep\1cabf8a760.jpg")
# # print(res)


import os
import cv2
import numpy as np
from keras.models import load_model

def predict(fn):
    dataset = read_dataset1(fn)
    (mnist_row, mnist_col, mnist_color) = 48, 48, 1

    dataset = dataset.reshape(dataset.shape[0], mnist_row, mnist_col, mnist_color)
    dataset = dataset / 255.0

    model = load_model(r"C:\Users\moham\OneDrive\Desktop\quicksort Blossom\myapp\model1.h5")

    predictions = model.predict(dataset, verbose=0)
    yhat_classes = np.argmax(predictions, axis=1)
    return yhat_classes

def read_dataset1(path):
    data_list = []
    file_path = os.path.join(path)
    img = cv2.imread(file_path, cv2.IMREAD_GRAYSCALE)
    res = cv2.resize(img, (48, 48), interpolation=cv2.INTER_CUBIC)
    data_list.append(res)
    return np.asarray(data_list, dtype=np.float32)

# Example usage:
# result = predict(r"E:\IV MEPPADI\sampledeep\1cabf8a760.jpg")
# print(result)
