<template>
  <div class="movie-card" @click="goToDetails">
    <img 
      v-if="movie.poster_path" 
      :src="'https://image.tmdb.org/t/p/w500' + movie.poster_path" 
      :alt="movie.title" 
      class="movie-poster" 
    />
    <div v-else class="movie-poster placeholder-poster">
      No Image Available
    </div>
    <div class="movie-info">
      <h3 class="movie-title" :title="movie.title">{{ movie.title }}</h3>
      <div class="movie-rating">
        <span>⭐</span> {{ movie.vote_average ? movie.vote_average.toFixed(1) : 'NR' }}
      </div>
    </div>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'

const props = defineProps({
  movie: Object
})

const router = useRouter()

const goToDetails = () => {
  router.push(`/movie/${props.movie.id}`)
}
</script>

<style scoped>
.placeholder-poster {
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--bg-color);
  color: var(--text-muted);
  font-size: 0.9rem;
  text-align: center;
}
</style>
