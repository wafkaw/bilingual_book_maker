
from book_maker.translator import MODEL_DICT
from book_maker.translator.zhipu_translator import ZhipuTranslator

def test_model_registration():
    # Check if model is in MODEL_DICT
    if "glm-4.6v-flash" in MODEL_DICT:
        print("SUCCESS: glm-4.6v-flash found in MODEL_DICT")
    else:
        print("FAILURE: glm-4.6v-flash NOT found in MODEL_DICT")

def test_translator_instantiation():
    # Attempt to create translator and set model
    try:
        # Mock key to avoid error if possible, or catch it
        # The constructor calls next(self.keys) which might fail if key list is empty/invalid
        # We'll pass a dummy key
        translator = ZhipuTranslator(key="test_key", language="zh")
        model = translator.set_glm_model("glm-4.6v-flash")
        if model == "GLM-4.6V-Flash":
             print(f"SUCCESS: Model set correctly to {model}")
        else:
             print(f"FAILURE: Model set to {model}, expected GLM-4.6V-Flash")
    except Exception as e:
        print(f"FAILURE: Instantiation raised exception: {e}")

if __name__ == "__main__":
    test_model_registration()
    test_translator_instantiation()
