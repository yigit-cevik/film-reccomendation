<template>
  <div class="home-container">
    <h2 class="section-title">{{ pageTitle }}</h2>
    
    <div v-if="loading" class="loading">Loading movies...</div>
    <div v-else-if="movies.length === 0" class="loading">No movies found.</div>
    <div v-else class="movie-grid">
      <MovieCard 
        v-for="movie in movies" 
        :key="movie.id" 
        :movie="movie" 
      />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch, computed } from 'vue'
import { useRoute } from 'vue-router'
import axios from 'axios'
import MovieCard from '../components/MovieCard.vue'

const route = useRoute()
const movies = ref([])
const loading = ref(true)

const pageTitle = computed(() => {
  if (route.query.search) return `Search Results for "${route.query.search}"`
  if (route.query.genre) return 'Genre Highlights'
  return 'Trending Movies'
})

const fetchMovies = async () => {
  loading.value = true
  movies.value = []
  try {
    let url = '/api/trending'
    let params = {}

    if (route.query.search) {
      url = '/api/search'
      params.q = route.query.search
    } else if (route.query.genre) {
      url = '/api/discover'
      params.with_genres = route.query.genre
    }

    const { data } = await axios.get(url, { params })
    movies.value = data.results || []
  } catch (error) {
    console.error('Error fetching movies:', error)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchMovies()
})

watch(() => route.query, () => {
  fetchMovies()
})
</script>

<style scoped>
.home-container {
  padding-top: 100px; /* Offset for fixed navbar */
  padding-bottom: 4rem;
}
</style>
