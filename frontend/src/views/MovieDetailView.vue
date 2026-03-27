<template>
  <div class="detail-container">
    <div v-if="loading" class="loading">Loading movie details...</div>
    <template v-else-if="movie">
      <div 
        class="detail-hero" 
        :style="{ backgroundImage: bgImage }"
      >
        <div class="detail-content">
          <h1 class="detail-title">{{ movie.title }}</h1>
          <div class="detail-meta">
            <span>{{ releaseYear }}</span>
            <span>⭐ {{ movie.vote_average?.toFixed(1) }}</span>
            <span>{{ runtime }}</span>
          </div>
          <p class="detail-overview">{{ movie.overview }}</p>
          <div style="margin-top: 1.5rem; display: flex; gap: 0.5rem; flex-wrap: wrap;">
            <span 
              v-for="genre in movie.genres" 
              :key="genre.id"
              class="glass-btn"
              style="font-size: 0.85rem; padding: 0.3rem 1rem;"
            >
              {{ genre.name }}
            </span>
          </div>
        </div>
      </div>
      
      <div class="recommendations-container" v-if="recommendations.length > 0">
        <h2 class="section-title">Similar Movies</h2>
        <div class="movie-grid">
          <MovieCard 
            v-for="rec in recommendations" 
            :key="rec.id" 
            :movie="rec" 
          />
        </div>
      </div>
    </template>
  </div>
</template>

<script setup>
import { ref, onMounted, computed, watch } from 'vue'
import { useRoute } from 'vue-router'
import axios from 'axios'
import MovieCard from '../components/MovieCard.vue'

const route = useRoute()
const movie = ref(null)
const recommendations = ref([])
const loading = ref(true)

const bgImage = computed(() => {
  return movie.value?.backdrop_path 
    ? `url(https://image.tmdb.org/t/p/original${movie.value.backdrop_path})` 
    : 'none'
})

const releaseYear = computed(() => {
  return movie.value?.release_date ? movie.value.release_date.substring(0, 4) : 'Unknown'
})

const runtime = computed(() => {
  return movie.value?.runtime ? `${movie.value.runtime} min` : ''
})

const fetchDetails = async (id) => {
  loading.value = true
  try {
    const { data: movieData } = await axios.get(`/api/movie/${id}`)
    movie.value = movieData
    
    // Fetch recommendations safely without blocking main info
    try {
      const { data: recsData } = await axios.get(`/api/recommendations/${id}`)
      recommendations.value = recsData.results.slice(0, 8) // Limit to 8
    } catch (e) {
      console.warn("Failed to load recommendations")
    }

  } catch (error) {
    console.error('Error fetching movie details:', error)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchDetails(route.params.id)
})

watch(() => route.params.id, (newId) => {
  if (newId) fetchDetails(newId)
})
</script>

<style scoped>
.recommendations-container {
  padding-bottom: 4rem;
}
</style>
