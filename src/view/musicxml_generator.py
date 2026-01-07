import music21
from src.model.musical_elements import Scale, Chord

class MusicXMLGenerator:
    def generate_scale_score(self, scale: Scale, filepath: str):
        score = music21.stream.Score()
        part = music21.stream.Part()
        part.id = 'part1'
        
        # Add notes
        m = music21.stream.Measure()
        m.append(music21.clef.TrebleClef())
        m.append(music21.key.Key('C')) # Assuming C Major for this specific task, or could be dynamic
        
        for note_obj in scale.notes:
            m21_note = music21.note.Note(note_obj.name)
            m21_note.quarterLength = note_obj.duration
            m.append(m21_note)
            
        part.append(m)
        score.insert(0, part)
        score.write('musicxml', fp=filepath)

    def generate_chord_score(self, chords: list[Chord], filepath: str):
        score = music21.stream.Score()
        part = music21.stream.Part()
        part.id = 'part1'
        
        m = music21.stream.Measure()
        m.append(music21.clef.TrebleClef())
        m.append(music21.key.Key('C'))
        
        for chord_obj in chords:
            notes_names = [n.name for n in chord_obj.notes]
            m21_chord = music21.chord.Chord(notes_names)
            m21_chord.quarterLength = 2.0 # Longer duration for chords
            m.append(m21_chord)
            
        part.append(m)
        score.insert(0, part)
        score.write('musicxml', fp=filepath)
