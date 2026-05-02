def parse_recipe_file(file_path):
    cook_book = {}
    with open(file_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()
    i = 0
    while i < len(lines):
        if lines[i].strip() == '':
            i += 1
            continue
        dish_name = lines[i].strip()
        i += 1
        ingredient_count = int(lines[i].strip())
        i += 1
        ingredients = []
        for j in range(ingredient_count):
            parts = lines[i].strip().split(' | ')
            ingredient_name = parts[0]
            quantity = int(parts[1])
            measure = parts[2]
            ingredients.append({
                'ingredient_name': ingredient_name,
                'quantity': quantity,
                'measure': measure
            })
            i += 1
        cook_book[dish_name] = ingredients
    return cook_book

if __name__ == '__main__':
    cook_book = parse_recipe_file('recipes.txt')
    print(cook_book)
