import os
import random


class BuildRandomizer:
    def __init__(self):
        self.champions = []
        self.roles = ['TOP', 'JGL', 'MID', 'ADC', 'SUP']
        self.spells = []
        self.items = []

    def load_data(self):
        root_path = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
        data_path = os.path.join(root_path, 'data')

        # Load Champions
        champ_path = os.path.join(data_path, 'champions')
        for champ_name in os.listdir(champ_path):
            self.champions.append(os.path.join(champ_path, champ_name))

        # Load spells
        spells_path = os.path.join(data_path, 'spells')
        for spell_name in os.listdir(spells_path):
            self.spells.append(os.path.join(spells_path, spell_name))

        # Load Items
        items_path = os.path.join(data_path, 'items')
        for item_name in os.listdir(items_path):
            self.items.append(os.path.join(items_path, item_name))

    def randomize(self):
        # Random Champion
        rand_champ_idx = random.randint(0, len(self.champions) - 1)
        rand_champ = self.champions[rand_champ_idx]

        # Random Role
        rand_role_idx = random.randint(0, len(self.roles) - 1)
        rand_role = self.roles[rand_role_idx]

        # Random Spells
        spells = self.spells.copy()
        if rand_role_idx == 1:  # JGL
            spell_f = spells[-2]
            spells.pop(-2)
            rand_spell_idx = random.randint(0, len(spells) - 1)
            spell_d = spells[rand_spell_idx]
        else:
            spells.pop(-2)
            rand_spell_d_idx = random.randint(0, len(spells) - 1)
            spell_d = spells[rand_spell_d_idx]
            spells.pop(rand_spell_d_idx)
            rand_spell_f_idx = random.randint(0, len(spells) - 1)
            spell_f = spells[rand_spell_f_idx]

        # Random Items
        items = self.items.copy()
        rand_items = []
        for _ in range(6):
            rand_item_idx = random.randint(0, len(items) - 1)
            rand_items.append(items[rand_item_idx])
            items.pop(rand_item_idx)

        return rand_champ, rand_role, spell_d, spell_f, rand_items
