
class ChordIdentifier:
    
    def __init__(self):
        
        self.notes = ["C", "C#", "D", "D#", "E", "F",
                      "F#", "G", "G#", "A", "A#", "B"]
        
        self.tuning = ["E", "A", "D", "G", "B", "E"]
        
        self.chord_dict = {(0,4,7):"maj", (0,3,7):"min", (0,3,6):"dim", 
                           (0,4,8):"aug", (0,2,7):"sus2", (0,5,7):"sus4", 
                           (0, 4, 7, 10):"dom7", (0, 3, 7, 10):"min7",
                           (0, 4, 7, 11):"maj7", (0, 3, 6, 10):"m7b5"
        }
        
    def get_note(self, string, fret):
        
        curString = self.notes.index(string)
        curString += fret
        
        return self.notes[curString % 12]
        
    def get_chord_notes(self, notes_on_fret):

        result = []
        for string, fret in zip(self.tuning, notes_on_fret):
            
            #Needs to be "if fret is not None:" rather than "if fret:" because we do not want a 0 or 1 result from the comparison
            #as the open strings are considered to be the 0th idx
            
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
        
    #Input: Array of notes
    def identify_chord(self, chord):
        
        if chord is None:
            return []
            
        root_note = None 
        chord_quality = None
        cur_intervals = None
        inversion = None
        matched_pattern = None
        root_present = None
        matches = []
        bass_note = self.get_bass_note(chord)
        filt_chord = self.get_unique_notes(chord)
        for note in filt_chord:
            cur_intervals = self.get_chord_intervals(note, filt_chord)
            
            if cur_intervals in self.chord_dict:
                root_note = note 
                chord_quality = self.chord_dict[cur_intervals]
                matched_pattern = cur_intervals
                inversion = self.get_inversion(root_note, bass_note, matched_pattern)
                root_present = root_note in filt_chord
                matches.append((root_note, chord_quality, inversion, bass_note, root_present))
                
        if len(matches) >= 1:
            return matches
            
        for note in self.notes:
            cur_intervals = self.get_chord_intervals(note, filt_chord)
            
            for pattern in self.chord_dict:
                if self.is_incomplete(cur_intervals, pattern):
                    root_note = note
                    chord_quality = self.chord_dict[pattern]
                    matched_pattern = pattern
                    inversion = self.get_inversion(root_note, bass_note, matched_pattern)
                    root_present = root_note in filt_chord
                    matches.append((root_note, chord_quality, inversion, bass_note, root_present))
                
        return sorted(matches, key=lambda x: x[4], reverse=True)
    
    #Input: string, string, tuple
    def get_inversion(self, root_note, bass_note, chord_intervals):
        
            inv_interval = self.get_interval(root_note, bass_note)
            
            for i in range(len(chord_intervals)):
                if inv_interval == chord_intervals[i]:
                    return i
                    
            return -1
        
    #Input: Array of strings
    def identify_chord_from_fret(self, chord_fret_nums):
        
        converted_chord = self.get_chord_notes(chord_fret_nums)
        return self.identify_chord(converted_chord)
        
        
    def get_missing_intervals(self, played, pattern):
        
        return set(pattern) - set(played)
        
    def is_incomplete(self, played, pattern):
        
        missing = self.get_missing_intervals(played, pattern)
        played = set(played)
        if len(missing) == 1 and played.issubset(pattern):
                return True
                
        return False
        
c = ChordIdentifier()
interval_B = ["B", "D", "F#"]
interval_C = c.get_chord_intervals("C", ["C", "E", "G"])
interval_A = c.get_chord_intervals("A", ["A", "C", "E"])
print(c.get_chord_intervals("C", ["C", "E", "G"]))
print(c.get_chord_intervals("A", ["A", "C", "E"]))
print(f"interval_B: {interval_B}")
print(f"interval_C: {interval_C}")
print(f"interval_A: {interval_A}")



print(f'Chord: {c.identify_chord(["E", "G"])}')







        
