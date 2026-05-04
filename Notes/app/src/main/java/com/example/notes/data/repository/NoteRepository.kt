package com.example.notes.data.repository

import kotlinx.coroutines.flow.Flow
import com.example.notes.data.local.NoteDao
import com.example.notes.data.model.Note

class NoteRepository(
    private val noteDao: NoteDao
) {
    val allNotes: Flow<List<Note>> = noteDao.getAllNotes()

    suspend fun insert(note: Note) {
        noteDao.insertNote(note)
    }

    suspend fun delete(note: Note) {
        noteDao.deleteNote(note)
    }
}