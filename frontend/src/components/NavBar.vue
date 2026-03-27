<template>
  <nav class="navbar">
    <router-link to="/" class="brand">CineMatch</router-link>
    <div class="nav-controls">
      <select v-model="selectedGenre" @change="onGenreChange" class="genre-select">
        <option value="">Trending (All)</option>
        <option v-for="genre in genres" :key="genre.id" :value="genre.id">
          {{ genre.name }}
        </option>
      </select>
      <input type="text" v-model="searchQuery" @keyup.enter="onSearch" placeholder="Search movies..." />
    </div>
  </nav>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'

const router = useRouter()
const genres = ref([])
const selectedGenre = ref('')
const searchQuery = ref('')

onMounted(async () => {
  try {
    const { data } = await axios.get('/api/genres')
    if (data.genres) {
      genres.value = data.genres
    }
  } catch (error) {
    console.error('Failed to load genres', error)
  }
})

const onGenreChange = () => {
  if (selectedGenre.value) {
    router.push({ path: '/', query: { genre: selectedGenre.value } })
  } else {
    router.push({ path: '/' })
  }
}

const onSearch = () => {
  if (searchQuery.value.trim()) {
    router.push({ path: '/', query: { search: searchQuery.value } })
    searchQuery.value = ''
  }
}
</script>

<style scoped>
.genre-select {
  cursor: pointer;
}
</style>
