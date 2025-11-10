<template>
  <div v-if="loading" class="fixed inset-0 bg-black/70 flex items-center justify-center z-50 backdrop-blur-sm">
    <div class="bg-zinc-900 rounded-lg p-6 flex flex-col items-center space-y-4 shadow-2xl border border-zinc-800">
      <div class="animate-spin rounded-full h-14 w-14 border-b-4 border-blue-600"></div>
      <span class="text-zinc-200 font-medium">Cargando...</span>
    </div>
  </div>
</template>

<script setup>
defineProps({
  loading: {
    type: Boolean,
    default: false
  }
});
</script>
