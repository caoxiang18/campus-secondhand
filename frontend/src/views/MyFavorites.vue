<template>
  <div class="favorites-page">
    <el-page-header content="我的收藏" @back="$router.push('/')" />

    <el-card class="favorites-card">
      <template #header>
        <div class="card-header">
          <span>我收藏的商品</span>
          <el-button @click="fetchFavorites">刷新</el-button>
        </div>
      </template>

      <el-empty
        v-if="!loading && favorites.length === 0"
        description="暂无收藏商品"
      />

      <el-row v-else :gutter="20">
        <el-col
          v-for="item in favorites"
          :key="item.id"
          :xs="24"
          :sm="12"
          :md="8"
          :lg="6"
        >
          <el-card class="favorite-card" shadow="hover">
            <div class="image-box" @click="goDetail(item.product)">
              <el-image
                v-if="item.product?.image_url"
                :src="getImageUrl(item.product.image_url)"
                fit="cover"
                class="product-image"
              >
                <template #error>
                  <div class="image-placeholder">图片加载失败</div>
                </template>
              </el-image>

              <div v-else class="image-placeholder">
                暂无图片
              </div>
            </div>

            <div class="product-info">
              <div class="title" @click="goDetail(item.product)">
                {{ item.product?.title || '商品不存在' }}
              </div>

              <div class="desc">
                {{ item.product?.description || '暂无描述' }}
              </div>

              <div class="bottom">
                <span class="price">￥{{ item.product?.price }}</span>

                <el-tag
                  size="small"
                  :type="getStatusType(item.product?.status)"
                >
                  {{ getStatusText(item.product?.status) }}
                </el-tag>
              </div>

              <div class="actions">
                <el-button
                  size="small"
                  type="primary"
                  plain
                  @click="goDetail(item.product)"
                >
                  查看详情
                </el-button>

                <el-button
                  size="small"
                  type="danger"
                  plain
                  @click="handleRemoveFavorite(item.product_id)"
                >
                  取消收藏
                </el-button>
              </div>

              <div class="time">
                收藏时间：{{ formatTime(item.created_at) }}
              </div>
            </div>
          </el-card>
        </el-col>
      </el-row>
    </el-card>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'

import {
  getMyFavoritesApi,
  removeFavoriteApi
} from '../api/favorite'

const loading = ref(false)
const favorites = ref([])

const getImageUrl = imageUrl => {
  if (!imageUrl) return ''
  if (imageUrl.startsWith('http')) return imageUrl
  return 'http://127.0.0.1:8000' + imageUrl
}

const formatTime = time => {
  if (!time) return ''
  return new Date(time).toLocaleString()
}

const getStatusText = status => {
  const map = {
    pending: '待审核',
    on_sale: '在售',
    trading: '交易中',
    sold: '已售出',
    rejected: '已驳回',
    off_shelf: '已下架'
  }

  return map[status] || status || '未知'
}

const getStatusType = status => {
  const map = {
    pending: 'warning',
    on_sale: 'success',
    trading: 'primary',
    sold: 'info',
    rejected: 'danger',
    off_shelf: 'info'
  }

  return map[status] || ''
}

const fetchFavorites = async () => {
  loading.value = true

  try {
    favorites.value = await getMyFavoritesApi()
  } finally {
    loading.value = false
  }
}

const goDetail = product => {
  if (!product) {
    ElMessage.warning('商品信息不存在')
    return
  }

  if (product.status !== 'on_sale') {
    ElMessage.warning('该商品当前不是在售状态，无法查看公开详情')
    return
  }

  window.location.href = `/products/${product.id}`
}

const handleRemoveFavorite = async productId => {
  await ElMessageBox.confirm(
    '确定要取消收藏该商品吗？',
    '取消收藏',
    {
      type: 'warning'
    }
  )

  await removeFavoriteApi(productId)
  ElMessage.success('已取消收藏')
  fetchFavorites()
}

onMounted(() => {
  fetchFavorites()
})
</script>

<style scoped>
.favorites-page {
  max-width: 1200px;
  margin: 0 auto;
  padding: 24px;
}

.favorites-card {
  margin-top: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.favorite-card {
  margin-bottom: 20px;
}

.image-box {
  width: 100%;
  height: 180px;
  background: #f0f2f5;
  border-radius: 6px;
  overflow: hidden;
  cursor: pointer;
}

.product-image {
  width: 100%;
  height: 180px;
  display: block;
}

.image-placeholder {
  width: 100%;
  height: 180px;
  background: #eef0f3;
  color: #999;
  display: flex;
  align-items: center;
  justify-content: center;
}

.product-info {
  padding-top: 12px;
}

.title {
  font-size: 16px;
  font-weight: bold;
  color: #1f2937;
  margin-bottom: 8px;
  cursor: pointer;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.title:hover {
  color: #409eff;
}

.desc {
  font-size: 13px;
  color: #666;
  height: 36px;
  line-height: 18px;
  overflow: hidden;
  margin-bottom: 12px;
}

.bottom {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.price {
  font-size: 18px;
  color: #f56c6c;
  font-weight: bold;
}

.actions {
  display: flex;
  gap: 8px;
  margin-top: 14px;
}

.time {
  margin-top: 10px;
  font-size: 12px;
  color: #999;
}
</style>