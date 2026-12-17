import json
import csv


class ChordIdentifier:
    
    def __init__(self):
    #                  0    1     2    3     4    5
        self.notes = ["C", "C#", "D", "D#", "E", "F",
                      "F#", "G", "G#", "A", "A#", "B"]
    #                  6     7    8     9    10    11   
        self.tuning = ["E", "A", "D", "G", "B", "E"]
                
        self.chord_descriptors = ("maj", "min", "dim", "aug", "5",
                                 "sus2", "sus4",
                                 "7", "maj7", "dim7",
                                  "6", "6/9", "9", "11", "13",
                                 "b5", "#5", "b9", "#9", "#11", "b13",
                                 "add2","add4", "add6", "addb9", "add9", "add#9", "add11" , "add#11", "addb13","add13", "addb9",
                                 "no3", "no5", "no7", "no9", "no11", "no13")
        self.chord_dict = {}
        # self.chord_dict = {(0,4,7):["maj"],        
        #                   (0, 4, 7, 9):["maj6"],                              
        #                   (0, 4, 7, 11):["maj7"], 
        #                   (0, 2, 4, 7, 9): ["maj6/9"],
        #                   (0, 2, 4, 7, 11):["maj9"],
        #                   (0, 2, 7, 11):["maj7Sus2"],
        #                   (0, 5, 7, 11):["maj7Sus4"],
                           
                           
        #                   (0, 3, 6, 10):["m7b5"],
                           
        #                   (0,3,7):["min"],
        #                   (0, 2, 3, 7):["minAdd9"],
        #                   (0, 2, 3, 7, 9): ["min6/9"],
        #                   (0, 3, 7, 9):["min6"],
        #                   (0, 3, 7, 10):["min7"],
        #                   (0, 3, 5, 7):["minAdd11"],
        #                   (0, 3, 7, 11):["minMaj7"],
                           
        #                   (0,3,6):["dim"],
        #                   (0, 3, 6, 9):["dim7", "dimAdd6"],
        #                   (0, 3, 6, 11):["dimMaj7"],
                           
        #                   (0, 4, 7, 10):["dom7"],
                           
        #                   (0,4,8):["aug"], 
        #                   (0, 4, 8, 11):["augMaj7"],
        #                   (0, 4, 8, 10):["aug7"],
                           
        #                   (0,2,7):["sus2"],
        #                   (0,5,7):["sus4"],

        #                   (0,2,7,10):["7sus2"],
        #                   (0,2,7,10):["7sus2"],
        #                   (0,5,7,10):["7sus4"],
                           
        #                   (0, 2, 4, 7):["add9"],
        #                   (0, 4, 5, 7):["add11"],
                           
        #                   (0, 2, 4, 7):["add9"]
        # }
        
    def add_chords_from_csv(self):
        with open("chord_intervals_100.csv", "r") as file:
            reader = csv.reader(file)
            next(reader)
            
            for row in reader:
                normalized_intervals = self.separate_intervals(row[0])
                qualities = self.normalize_chord_quality(list(filter(None, row[1:])))
                self.add_chord(normalized_intervals, [qualities])
     
    def separate_intervals(self, inp_str):
        inp_str = inp_str.replace(' ', '')
        result = []
        i = 0
        prev = -1
        
        while i < len(inp_str):
            
            cur_val = int(inp_str[i])
            if cur_val > prev:
                result.append(cur_val)
                prev = cur_val
                i += 1
            elif i + 1 < len(inp_str):
                
                combined_str = inp_str[i] + inp_str[i + 1]
                cur_val = int(combined_str)
                if cur_val >= prev:
                    result.append(cur_val)
                    prev = cur_val
                    i += 2
                    
        return tuple(result)
            
    def normalize_chord_quality(self, inp_list):
        result = ""
        result += inp_list[0]
        for quality in inp_list[1:]:

            quality = quality.capitalize()
            curAlphaCount = sum(1 for char in quality if char.isalpha())

            if curAlphaCount > 3:
                # check if there are 6 letters or more
                quality = list(quality)

                quality = "".join([quality[i].upper() if i % 3 == 0 else quality[i] for i, char in enumerate(quality)])

            result += quality
                    
        return result

    def load_chords(self):

        with open("chords.json", "r") as file:
            data = json.load(file)
            
        for intervals, qualities in data.items():
            self.chord_dict |= {tuple(map(int, intervals.split(","))):qualities}
            
        print(self.chord_dict)
        
    def add_chord(self, intervals, quality):
        if intervals not in self.chord_dict:
            self.chord_dict |= {intervals:quality}
            return True
        else:
            return False

    def remove_chord(self, intervals):
        if self.chord_dict.pop(intervals, None) != None:
            return True
        else:
            return False
        
    def save_chords(self):
        with open("chords.json", "w") as file:
            json.dump(self.chord_dict, file)

    def save_a_chord(self, intervals, qualities):
        pass
       
    def print_chords(self):
        print(self.chord_dict)
        
    def get_note(self, string, fret):
        
        curString = self.notes.index(string)
        curString += fret
        
        return self.notes[curString % 12]
        
    def chord_num_to_note(self, notes_on_fret):

        result = []
        for string, fret in zip(self.tuning, notes_on_fret):
            
            if fret is not None:
                result.append(self.get_note(string, fret))
            else:
                result.append(None)
                
        return result
        
    def get_unique_notes(self, chord):
        
        result = []
        for note in chord:
            if note not in result and note is not None:
                result.append(note)
                    
        return result
    #Input: Array of notes
    def get_bass_note(self, chord):
        
        for note in chord:
            if note is not None:
                return note
                
        return None
                
    def get_interval(self, root, note):
        root_val = self.notes.index(root)
        note_val = self.notes.index(note)
        return (note_val - root_val) % 12
    #Input: Array of notes filtered by unique 
    def get_chord_intervals(self, root, chord):
        
        return tuple(sorted(self.get_interval(root, note) for note in chord))
        
    def get_missing_intervals(self, played, pattern):
        
        return set(pattern) - set(played)
        
    def assign_chord_to_tuple(self, root_note, chord_quality, matched_pattern, bass_note, filt_chord):
        return (root_note, 
                chord_quality,
                self.get_inversion(root_note, bass_note, matched_pattern),
                bass_note, 
                root_note in filt_chord)
    #Input: string, string, tuple
    def get_inversion(self, root_note, bass_note, chord_intervals):
        
            inv_interval = self.get_interval(root_note, bass_note)
            
            for i in range(len(chord_intervals)):
                if inv_interval == chord_intervals[i]:
                    return i
                    
            return -1
    #Input: Array of strings
    def identify_chord_from_fret(self, chord_fret_nums):
        
        converted_chord = self.chord_num_to_note(chord_fret_nums)
        return self.identify_chord(converted_chord)
        
    def is_incomplete(self, played, pattern):
        
        missing = self.get_missing_intervals(played, pattern)
        played = set(played)
        if len(missing) == 1 and played.issubset(pattern):
                return True
                
        return False
    #Uses chord.dict - Update Function to accept the new list value type    
    def identify_chord(self, chord):
        self.add_chords_from_csv() #Temporary, for testing purposes only. Should belong in the program set up function
        if chord is None:
            return []
            
        matches = []
        bass_note = self.get_bass_note(chord)
        filt_chord = self.get_unique_notes(chord)
        for note in filt_chord:
            
            cur_intervals = self.get_chord_intervals(note, filt_chord)

            if cur_intervals in self.chord_dict:

                matches.append(
                    self.assign_chord_to_tuple(
                        note, self.chord_dict[cur_intervals], 
                        cur_intervals, bass_note, filt_chord
                    )
                )
                
        if len(matches) >= 1:
            return matches
            
        for note in self.notes:
            cur_intervals = self.get_chord_intervals(note, filt_chord)
            
            for pattern in self.chord_dict:
                if self.is_incomplete(cur_intervals, pattern):
                    matches.append(
                        self.assign_chord_to_tuple(
                            note, self.chord_dict[pattern], 
                            pattern, bass_note, filt_chord
                        )
                    )
                
        return sorted(matches, key=lambda x: x[4], reverse=True)

    def norm_inp_notes(self, usr_inp):
        
        inp = self.split_notes_and_sharps(usr_inp)
        result = []
        
        for note in inp:
            result.append(note.upper())
            
        for idx in range(len(result)):
            if result[idx] == "X":
                result[idx] = None

        return result
                
    def is_input_all_valid_notes(self, inp):
                
        if len(inp) != 6:
            return False
                
        if all(v is None for v in inp) == True:
            return False
        
        for note in inp:
            if note not in self.notes and note is not None:
                print(f'Note not in self.notes {note} and not is not None')
                return False
        
        return True
        
    def split_notes_and_sharps(self, inp):
        result = []
        i = 0
        while i < (len(inp)):
            
            note = inp[i]
            if i + 1 < len(inp) and inp[i + 1] == "#":
                note = inp[i] + inp[i+1]
                i += 1
                    
            result.append(note)
            i += 1
            
        return result
        
    def program_menu(self):
        print(f"Welcome to the Chord Identifier!")
        print(f"Please select one of the following Menu Options")
        
        # self.add_chords_from_csv()
        active = True
        
        while active:
            selection = input("1: Chord Identifier 2: Add New Chords 3: View Chord List 4: Quit\n")
            match selection:
                case "1":
                    selection = self.program_loop(selection)
                    print()
                case "2":
                    selection = self.program_loop(selection)
                    print()
                case "3":
                    selection = self.program_loop(selection)
                    print()
                case "4":
                    print("Goodbye!")
                    active = False 
                case _:
                    print("Unknown command")

    def normalize_int_and_qualities(self, usr_inp):
        inp_list = usr_inp.split(",")
        print(f'Inp_List: {inp_list}')

        intervals = self.separate_intervals(inp_list[0])

        qualities = self.normalize_chord_quality(inp_list[1:])

        return intervals, qualities
        
    def program_loop(self, selection):
        active = True
        
        match selection:

            case "1":
                while active:
                    usr_inp = input("Please provide a guitar chord using notes. For muted strings use: \"x\"\nExample: gcacf#d\nEnter \"q\" to quit\n ")
                    if self.quit_program(usr_inp):
                        active = False
                        break
                    
                    norm_inp = self.norm_inp_notes(usr_inp)
                    if self.is_input_all_valid_notes(norm_inp):
                        self.print_chord_info(self.identify_chord(norm_inp))
                    else:
                        print("Invalid Chord!")
                return "4"
            case "2":
                while active:
                    usr_inp = input( "Please provide a semitone interval pattern and provide chord qualities.\nEx "
                                    +"\"0 1 2 3\",maj7,sus2,6/9\nEnter \"q\" to quit\n"
                                    )
                    norm_inp = self.normalize_int_and_qualities(usr_inp)
                    if self.add_chord(norm_inp[0], norm_inp[1]):
                        print("Chord Successfully Added")

                    # self.save_chords()
                    if self.quit_program(usr_inp):
                        active = False
                        break
            case "3":
                print(f'Chord list: {self.chord_dict}')
                return "4"
            case _:
                pass
        
    def quit_program(self, inp):
        
        if inp.upper() == "Q" or inp.upper() == "QUIT":
            return True
        
        return False
            
    def print_chord_info(self, match_list):
        items = ["Root", "Quality", "Inversion", "Bass", "Complete"]
        chord_tuple = match_list[0]
        for i in range(len(chord_tuple)):
            print(f'{items[i]}: {chord_tuple[i]}', end=" | ")
        print(f'')
       
    def prepare_chord_to_save(self, interval, quality):
        interval_str = " ".join([str(i) for i in intervals])
        for quality in qualities:
            interval_str += "," + quality
        return interval_str


    #Precondition - Every input string will contain a valid combination of qualities. 
    #Loop Invariants 
    # 1 the number of letters in results + cur_quality must equal the number of letters
    #from qualities[:i] (up to i)

    # 2 any quality in result must be in chord_descriptors

    #Postcondition - every quality will be separated in the result list.
    # Every quality must maintain the same letters and order from the input string


    def separate_qualities(self, qualities):
        qualities = qualities.lower()
        result = []
        cur_quality = ""
        i = 0
        while i < len(qualities):

            ext_quality = ""
            cur_quality += qualities[i]

            if i < len(qualities) - 1:
                ext_quality = cur_quality + qualities[i + 1]                

            if cur_quality in self.chord_descriptors:

                if ext_quality in self.chord_descriptors:
                    result.append(ext_quality)
                    i+=1
                    
                elif not any(des.startswith(ext_quality) for des in self.chord_descriptors):
                    result.append(cur_quality)
              
                cur_quality = ""

            i+=1
        return result


c = ChordIdentifier()
# c.program_menu()
# inp = c.normalize_int_and_qualities("0 4 7,maj7,augMaj7")
# print(inp)
# print(f'Prepare chord to save: {c.prepare_chord_to_save(inp)}')
# c.add_chord(inp[0], inp[1])
# c.print_chords()
# # c.save_chords()
# print(c.save_a_chord(inp[0], [inp[1]]))
print(c.separate_qualities("maj7AugMaj7Sus2Sus413"))
print(c.separate_qualities("7"))
print(c.separate_qualities("maj76"))
print(c.separate_qualities("maj7sus46/9"))
print(c.separate_qualities("maj7sus4add9"))

# if __name__ == "__main__":
#     import unittest
#     from Testing import TestFunctionality
    
#     suite = unittest.TestLoader().loadTestsFromTestCase(TestFunctionality)
#     result = unittest.TextTestRunner(verbosity=2).run(suite)
#     total = len(TestFunctionality.test_cases)
#     failed = len(result.failures)
#     errors = len(result.errors)
#     passed = total - failed - errors
#     print(f"Total: {total}")
#     print(f"Passed: {passed}")
#     print(f"Failed: {failed}")
#     print(f"Errors: {errors}")
#     print(f"Pass rate: {passed / total * 100:.2f}%")


        
