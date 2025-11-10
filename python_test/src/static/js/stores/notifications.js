import { ref } from 'vue';
import { defineStore } from 'pinia';

export const useNotificationStore = defineStore('notifications', () => {
  const notifications = ref([]);
  let nextId = 1;

  const show = (message, type = 'success') => {
    const id = nextId++;
    notifications.value.push({ id, message, type });

    setTimeout(() => {
      remove(id);
    }, 3000);
  };

  const remove = (id) => {
    const index = notifications.value.findIndex(n => n.id === id);
    if (index !== -1) {
      notifications.value.splice(index, 1);
    }
  };

  return {
    notifications,
    show,
    remove
  };
});
