package com.example.notes.data.remote

import io.github.jan.supabase.createSupabaseClient
import io.github.jan.supabase.postgrest.Postgrest

object SupabaseClient {
    val supabase = createSupabaseClient(
        supabaseUrl = "YOUR_PROJECT_URL",
        supabaseKey = "YOUR_PROJECT_PUBLISHABLE_OR_ANON_KEY"
    ) {
        install(Postgrest)
    }
}