import numpy as np
import os

def save_test_results(base_path, test_name, description, *np_files):
    
    # saves files using np.savez

    # returns :
        # test_path : str path to the test's .npz location
    
    # parameters :
        # base_path : str path to base file folder
        # test_name : str name of test
        # saved_objects : str list of objects saved
        # description : str description of test
        # np_files : np objects to be saved
    
    
    dir_path = os.path.join(base_path, test_name)
    try:
        os.mkdir(dir_path)
    except:
        print("Directory may already exist; error creating directory at path:", dir_path)
        #pass
    
    file_name = f"{np.random.randint(0,16**4):04x}"
    while file_name + ".npz" in os.listdir(dir_path):
        file_name = f"{np.random.randint(0,16**4):04x}"

    npsv_filepath = os.path.join(dir_path, file_name + ".npz")
    desc_filepath = os.path.join(dir_path, file_name + ".txt")

    with open(desc_filepath, "w") as text_file:
        text_file.write(test_name + " " + file_name + " : \n" + description)
        
    np.savez(npsv_filepath, *np_files)

    return npsv_filepath
    


def load_test_results(npsv_filepath):

    # loads the saved file of save_test_results

    # returns :
        # npsv_file : saved .npz object
    
    # parameters :
        # npsv_filepath : str path to the .npz file
        
    npsv_file = np.load(npsv_filepath)
    return npsv_file