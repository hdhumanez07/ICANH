import { defineStore } from 'pinia';
import { ref } from 'vue';

export const useNotificationStore = defineStore('notifications', () => {
  const notifications = ref([]);

  const show = (message, type = 'success') => {
    const notification = {
      id: Date.now(),
      message,
      type
    };
    notifications.value.push(notification);

    setTimeout(() => {
      remove(notification.id);
    }, 4000);
  };

  const remove = (id) => {
    const index = notifications.value.findIndex(n => n.id === id);
    if (index > -1) {
      notifications.value.splice(index, 1);
    }
  };

  return {
    notifications,
    show,
    remove
  };
});
