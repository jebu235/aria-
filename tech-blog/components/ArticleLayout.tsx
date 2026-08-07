import React from 'react';

interface ArticleLayoutProps {
  children: React.ReactNode;
}

export default function ArticleLayout({ children }: ArticleLayoutProps) {
  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
      <div className="lg:grid lg:grid-cols-12 lg:gap-8">

        {/* Main Content Area */}
        <div className="lg:col-span-8 xl:col-span-9">
          <article className="prose prose-blue max-w-none">
            {children}

            {/* In-content Ad Space */}
            <div className="my-8 p-4 bg-gray-100 border border-gray-200 text-center text-gray-500 rounded-lg h-32 flex items-center justify-center">
              Ad Space placeholder
            </div>

          </article>
        </div>

        {/* Sidebar */}
        <div className="hidden lg:block lg:col-span-4 xl:col-span-3">
          <div className="sticky top-24 space-y-8">

            {/* Sidebar Ad Space 1 */}
            <div className="bg-gray-100 border border-gray-200 text-center text-gray-500 rounded-lg h-64 flex items-center justify-center">
              Ad Space placeholder (Sidebar)
            </div>

            {/* Sidebar Ad Space 2 */}
            <div className="bg-gray-100 border border-gray-200 text-center text-gray-500 rounded-lg h-96 flex items-center justify-center">
              Ad Space placeholder (Sidebar)
            </div>

          </div>
        </div>

      </div>
    </div>
  );
}
